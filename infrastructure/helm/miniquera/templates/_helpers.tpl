{{/*
Expand the name of the chart.
*/}}
{{- define "miniquera.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create a default fully qualified app name.
*/}}
{{- define "miniquera.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{/*
Create chart name and version as used by the chart label.
*/}}
{{- define "miniquera.chart" -}}
{{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Common labels
*/}}
{{- define "miniquera.labels" -}}
helm.sh/chart: {{ include "miniquera.chart" . }}
{{ include "miniquera.selectorLabels" . }}
{{- if .Chart.AppVersion }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
{{- end }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
Selector labels
*/}}
{{- define "miniquera.selectorLabels" -}}
app.kubernetes.io/name: {{ include "miniquera.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}

{{/*
Create the name of the service account to use
*/}}
{{- define "miniquera.serviceAccountName" -}}
{{- if .Values.serviceAccount.create }}
{{- default (include "miniquera.fullname" .) .Values.serviceAccount.name }}
{{- else }}
{{- default "default" .Values.serviceAccount.name }}
{{- end }}
{{- end }}

{{/*
Create the database host
*/}}
{{- define "miniquera.databaseHost" -}}
{{- if .Values.database.postgresql.enabled }}
{{- printf "%s-postgresql" .Release.Name }}
{{- else }}
{{- .Values.database.host }}
{{- end }}
{{- end }}

{{/*
Create the RabbitMQ host
*/}}
{{- define "miniquera.rabbitmqHost" -}}
{{- if .Values.rabbitmq.enabled }}
{{- printf "%s-rabbitmq" .Release.Name }}
{{- else }}
{{- .Values.rabbitmq.host | default "rabbitmq" }}
{{- end }}
{{- end }}

{{/*
Create the Redis host
*/}}
{{- define "miniquera.redisHost" -}}
{{- if .Values.redis.enabled }}
{{- printf "%s-redis-master" .Release.Name }}
{{- else }}
{{- .Values.redis.host | default "redis" }}
{{- end }}
{{- end }}

{{/*
Get the database password
*/}}
{{- define "miniquera.databasePassword" -}}
{{- if .Values.database.existingSecret }}
{{- .Values.database.password | default (lookup "v1" "Secret" .Release.Namespace .Values.database.existingSecret).data.password | b64dec }}
{{- else if .Values.database.password }}
{{- .Values.database.password }}
{{- else }}
{{- include "common.secrets.passwords.manage" (dict "secret" (printf "%s-db" .Release.Name) "key" "password" "providedValues" (list "database.password") "context" $) }}
{{- end }}
{{- end }}

{{/*
Get the RabbitMQ password
*/}}
{{- define "miniquera.rabbitmqPassword" -}}
{{- if .Values.rabbitmq.auth.existingSecret }}
{{- .Values.rabbitmq.auth.password | default (lookup "v1" "Secret" .Release.Namespace .Values.rabbitmq.auth.existingSecret).data.rabbitmq-password | b64dec }}
{{- else if .Values.rabbitmq.auth.password }}
{{- .Values.rabbitmq.auth.password }}
{{- else }}
{{- include "common.secrets.passwords.manage" (dict "secret" (printf "%s-rabbitmq" .Release.Name) "key" "rabbitmq-password" "providedValues" (list "rabbitmq.auth.password") "context" $) }}
{{- end }}
{{- end }}
