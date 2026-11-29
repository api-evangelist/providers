---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-11-28'
api_count: 3
apis:
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: Legacy v1 datasets surface. Create a dataset, append rows, set field types, parse fields, list and delete. Authenticated with an api_key query parameter on GET and an api_key JSON body field on POST/D
  name: Akkio Datasets API
  slug: akkio-datasets-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: Legacy v1 models surface. List trained models and POST rows to a model to receive predictions with per-class probabilities. Akkio's own docs describe the newer /api/v1 Training routes as a better-desi
  name: Akkio Models API
  slug: akkio-models-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Ad Analytics API from Akkio — 32 operation(s) for ad analytics.
  name: Akkio Ad Analytics API
  slug: akkio-ad-analytics-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The admin API from Akkio — 2 operation(s) for admin.
  name: Akkio Admin API
  slug: akkio-admin-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The API Specification API from Akkio — 2 operation(s) for api specification.
  name: Akkio API Specification API
  slug: akkio-api-specification-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Async Job API from Akkio — 2 operation(s) for async job.
  name: Akkio Async Job API
  slug: akkio-async-job-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The audience API from Akkio — 27 operation(s) for audience.
  name: Akkio Audience API
  slug: akkio-audience-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Audiences API from Akkio — 3 operation(s) for audiences.
  name: Akkio Audiences API
  slug: akkio-audiences-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Auth Integration API from Akkio — 1 operation(s) for auth integration.
  name: Akkio Auth Integration API
  slug: akkio-auth-integration-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The chart API from Akkio — 4 operation(s) for chart.
  name: Akkio Chart API
  slug: akkio-chart-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore API from Akkio — 28 operation(s) for chat explore.
  name: Akkio Chat Explore API
  slug: akkio-chat-explore-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore Chart Update API from Akkio — 1 operation(s) for chat explore chart update.
  name: Akkio Chat Explore Chart Update API
  slug: akkio-chat-explore-chart-update-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore Ratings API from Akkio — 1 operation(s) for chat explore ratings.
  name: Akkio Chat Explore Ratings API
  slug: akkio-chat-explore-ratings-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore Suggestions API from Akkio — 1 operation(s) for chat explore suggestions.
  name: Akkio Chat Explore Suggestions API
  slug: akkio-chat-explore-suggestions-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Clone Lifecycle API from Akkio — 1 operation(s) for clone lifecycle.
  name: Akkio Clone Lifecycle API
  slug: akkio-clone-lifecycle-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Cluster Suggestions API from Akkio — 1 operation(s) for cluster suggestions.
  name: Akkio Cluster Suggestions API
  slug: akkio-cluster-suggestions-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Create Integration Output API from Akkio — 1 operation(s) for create integration output.
  name: Akkio Create Integration Output API
  slug: akkio-create-integration-output-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Dashboard Name API from Akkio — 1 operation(s) for dashboard name.
  name: Akkio Dashboard Name API
  slug: akkio-dashboard-name-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Data Sources API from Akkio — 5 operation(s) for data sources.
  name: Akkio Data Sources API
  slug: akkio-data-sources-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Dataset Snapshot API from Akkio — 1 operation(s) for dataset snapshot.
  name: Akkio Dataset Snapshot API
  slug: akkio-dataset-snapshot-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Dataset Updates API from Akkio — 1 operation(s) for dataset updates.
  name: Akkio Dataset Updates API
  slug: akkio-dataset-updates-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The distribution API from Akkio — 3 operation(s) for distribution.
  name: Akkio Distribution API
  slug: akkio-distribution-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Entertainment Suite API from Akkio — 5 operation(s) for entertainment suite.
  name: Akkio Entertainment Suite API
  slug: akkio-entertainment-suite-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Event Handler API from Akkio — 1 operation(s) for event handler.
  name: Akkio Event Handler API
  slug: akkio-event-handler-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The FastAPI API from Akkio — 3 operation(s) for fastapi.
  name: Akkio Fast API
  slug: akkio-fastapi-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Forecast Preview API from Akkio — 1 operation(s) for forecast preview.
  name: Akkio Forecast Preview API
  slug: akkio-forecast-preview-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Document Upload Url API from Akkio — 1 operation(s) for generate document upload url.
  name: Akkio Generate Document Upload Url API
  slug: akkio-generate-document-upload-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Download Url API from Akkio — 1 operation(s) for generate download url.
  name: Akkio Generate Download Url API
  slug: akkio-generate-download-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Download Url With Dataset Id API from Akkio — 1 operation(s) for generate download url with dataset id.
  name: Akkio Generate Download Url With Dataset Id API
  slug: akkio-generate-download-url-with-dataset-id-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Upload Dataset Url API from Akkio — 1 operation(s) for generate upload dataset url.
  name: Akkio Generate Upload Dataset Url API
  slug: akkio-generate-upload-dataset-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Upload Url API from Akkio — 1 operation(s) for generate upload url.
  name: Akkio Generate Upload Url API
  slug: akkio-generate-upload-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generative Dashboard API from Akkio — 3 operation(s) for generative dashboard.
  name: Akkio Generative Dashboard API
  slug: akkio-generative-dashboard-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Get Cleaning Ops API from Akkio — 1 operation(s) for get cleaning ops.
  name: Akkio Get Cleaning Ops API
  slug: akkio-get-cleaning-ops-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Group Forecast API from Akkio — 1 operation(s) for group forecast.
  name: Akkio Group Forecast API
  slug: akkio-group-forecast-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Health API from Akkio — 1 operation(s) for health.
  name: Akkio Health API
  slug: akkio-health-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Health Check API from Akkio — 1 operation(s) for health check.
  name: Akkio Health Check API
  slug: akkio-health-check-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Hubspot Contacts API from Akkio — 1 operation(s) for hubspot contacts.
  name: Akkio Hubspot Contacts API
  slug: akkio-hubspot-contacts-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Images API from Akkio — 4 operation(s) for images.
  name: Akkio Images API
  slug: akkio-images-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Inference API from Akkio — 1 operation(s) for inference.
  name: Akkio Inference API
  slug: akkio-inference-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Inference Status API from Akkio — 1 operation(s) for inference status.
  name: Akkio Inference Status API
  slug: akkio-inference-status-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The insight API from Akkio — 1 operation(s) for insight.
  name: Akkio Insight API
  slug: akkio-insight-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Integrations API from Akkio — 35 operation(s) for integrations.
  name: Akkio Integrations API
  slug: akkio-integrations-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The knowledge API from Akkio — 3 operation(s) for knowledge.
  name: Akkio Knowledge API
  slug: akkio-knowledge-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The List Categorical Field Values API from Akkio — 1 operation(s) for list categorical field values.
  name: Akkio List Categorical Field Values API
  slug: akkio-list-categorical-field-values-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The List Flow Fields API from Akkio — 1 operation(s) for list flow fields.
  name: Akkio List Flow Fields API
  slug: akkio-list-flow-fields-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The List Zapier Flows API from Akkio — 1 operation(s) for list zapier flows.
  name: Akkio List Zapier Flows API
  slug: akkio-list-zapier-flows-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The llm_meltano_helper API from Akkio — 1 operation(s) for llm_meltano_helper.
  name: Akkio Llm Meltano Helper API
  slug: akkio-llm-meltano-helper-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Llm Summarizer API from Akkio — 1 operation(s) for llm summarizer.
  name: Akkio Llm Summarizer API
  slug: akkio-llm-summarizer-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Location Intelligence API from Akkio — 5 operation(s) for location intelligence.
  name: Akkio Location Intelligence API
  slug: akkio-location-intelligence-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The measurement API from Akkio — 10 operation(s) for measurement.
  name: Akkio Measurement API
  slug: akkio-measurement-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Merge API from Akkio — 1 operation(s) for merge.
  name: Akkio Merge API
  slug: akkio-merge-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Merge Status API from Akkio — 1 operation(s) for merge status.
  name: Akkio Merge Status API
  slug: akkio-merge-status-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The metrics API from Akkio — 1 operation(s) for metrics.
  name: Akkio Metrics API
  slug: akkio-metrics-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The modeling API from Akkio — 12 operation(s) for modeling.
  name: Akkio Modeling API
  slug: akkio-modeling-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Nonce API from Akkio — 1 operation(s) for nonce.
  name: Akkio Nonce API
  slug: akkio-nonce-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Parse API from Akkio — 1 operation(s) for parse.
  name: Akkio Parse API
  slug: akkio-parse-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The platform-one API from Akkio — 2 operation(s) for platform-one.
  name: Akkio Platform One API
  slug: akkio-platform-one-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Projects API from Akkio — 2 operation(s) for projects.
  name: Akkio Projects API
  slug: akkio-projects-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Proof of Concept API from Akkio — 15 operation(s) for proof of concept.
  name: Akkio Proof of Concept API
  slug: akkio-proof-of-concept-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Refresh API from Akkio — 1 operation(s) for refresh.
  name: Akkio Refresh API
  slug: akkio-refresh-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Refresh Live Flow Dataset API from Akkio — 4 operation(s) for refresh live flow dataset.
  name: Akkio Refresh Live Flow Dataset API
  slug: akkio-refresh-live-flow-dataset-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Rfm API from Akkio — 6 operation(s) for rfm.
  name: Akkio Rfm API
  slug: akkio-rfm-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The RFM UPC Processing API from Akkio — 4 operation(s) for rfm upc processing.
  name: Akkio RFM UPC Processing API
  slug: akkio-rfm-upc-processing-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The segment API from Akkio — 3 operation(s) for segment.
  name: Akkio Segment API
  slug: akkio-segment-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Shopify API from Akkio — 3 operation(s) for shopify.
  name: Akkio Shopify API
  slug: akkio-shopify-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Slack App API from Akkio — 5 operation(s) for slack app.
  name: Akkio Slack App API
  slug: akkio-slack-app-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Snapshot API from Akkio — 1 operation(s) for snapshot.
  name: Akkio Snapshot API
  slug: akkio-snapshot-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Stats API from Akkio — 3 operation(s) for stats.
  name: Akkio Stats API
  slug: akkio-stats-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Status API from Akkio — 1 operation(s) for status.
  name: Akkio Status API
  slug: akkio-status-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Synthetics API from Akkio — 6 operation(s) for synthetics.
  name: Akkio Synthetics API
  slug: akkio-synthetics-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Train API from Akkio — 1 operation(s) for train.
  name: Akkio Train API
  slug: akkio-train-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Training API from Akkio — 3 operation(s) for training.
  name: Akkio Training API
  slug: akkio-training-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Transforms API from Akkio — 4 operation(s) for transforms.
  name: Akkio Transforms API
  slug: akkio-transforms-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Transforms (SQL) API from Akkio — 2 operation(s) for transforms (sql).
  name: Akkio Transforms (SQL) API
  slug: akkio-transforms-sql-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Version API from Akkio — 1 operation(s) for version.
  name: Akkio Version API
  slug: akkio-version-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Webhook API from Akkio — 3 operation(s) for webhook.
  name: Akkio Webhook API
  slug: akkio-webhook-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Zapier Api API from Akkio — 1 operation(s) for zapier api.
  name: Akkio Zapier API
  slug: akkio-zapier-api-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The OAuth API from Akkio — 3 operation(s) for oauth.
  name: Akkio O Auth API
  slug: akkio-oauth-api
artifact_total: 92
collections:
- collection_type: open
  name: Akkio Datasets API
  slug: open-akkio-datasets-api
- collection_type: open
  name: Akkio Datasets Models API
  slug: open-akkio-models-api
common:
- group: other
  href: https://artifacts.apis.io/akkio/capabilities/akkio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/akkio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/akkio/security/akkio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akkio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akkio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.akkio.com/akkio-docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akkio.com/akkio-docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.akkio.com/akkio-docs/endpoints-and-schemas/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akkio.com/akkio-docs/rest-api/api-introduction/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.akkio.com/akkio-help-center
- group: company
  title: ''
  type: Blog
  url: https://www.akkio.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akkio-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.akkio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.akkio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akkio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akkio.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.akkio.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.akkio.com/security
- group: auth
  href: https://artifacts.apis.io/akkio/security/akkio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akkio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/akkio/security/akkio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/akkio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/akkio/authentication/akkio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akkio-authentication.yml
- group: design
  href: https://artifacts.apis.io/akkio/conventions/akkio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/akkio-conventions.yml
- group: design
  href: https://artifacts.apis.io/akkio/conformance/akkio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akkio-conformance.yml
- group: design
  href: https://artifacts.apis.io/akkio/data-model/akkio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akkio-data-model.yml
- group: design
  href: https://artifacts.apis.io/akkio/lifecycle/akkio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akkio-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/akkio/packages/akkio-packages.yml
  title: ''
  type: Packages
  url: packages/akkio-packages.yml
- group: build
  href: https://artifacts.apis.io/akkio/packages/akkio-packages.yml
  title: ''
  type: SDKs
  url: packages/akkio-packages.yml
- group: agent
  href: https://artifacts.apis.io/akkio/llms/akkio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akkio-llms.txt
- group: agent
  href: https://artifacts.apis.io/akkio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/akkio/openapi/_original/akkio-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/akkio-api-openapi.yml
- group: operate
  href: https://artifacts.apis.io/akkio/rate-limits/akkio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akkio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akkio/plans/akkio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akkio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/akkio/errors/akkio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akkio-problem-types.yml
- group: other
  href: https://artifacts.apis.io/akkio/overlays/akkio-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akkio-public-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/akkio/openapi/_original/akkio-public-api-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/akkio-public-api-openapi.yaml
- group: commercial
  href: https://artifacts.apis.io/akkio/terms/akkio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akkio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akkio/privacy/akkio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akkio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akkio/compliance/akkio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akkio-compliance.yml
- group: other
  href: https://artifacts.apis.io/akkio/eligibility/akkio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akkio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/akkio/data-license/akkio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akkio-data-license.yml
created: '2026-07-17'
description: 'Akkio is a no-code predictive AI and AI-workflow-automation platform built for media agencies and data providers. Teams use it to activate data across the campaign lifecycle: audience segmentation, propensity modeling, RFM analysis, media-mix modeling, performance measurement, and campaign-strategy development, all from unified intelligence. Beyond the app, Akkio ships a developer REST API on https://api.akkio.com in two generations: the legacy /v1 datasets and models routes (api_key in query or body), and the current "Akkio Public API (Beta)" at /api/v1, which covers projects, asynchronous model training and Chat Explore natural-language querying behind an X-API-Key header. Akkio publishes its own OpenAPI 3.1.0 document at /api/v1/api.yaml with a Swagger UI at /api/v1/docs and documents generating clients from it; the two first-party SDKs (PyPI and npm `akkio`) cover only the legacy surface and have not been released since 2021. The company is SOC 2 Type 2 and HIPAA compliant
  (verified via Drata).'
finops:
- has_sources: true
  method: derived
  name: Akkio Finops
  primary_unit: ''
  service_category: ''
  slug: akkio-finops
  template: true
image: https://cdn.prod.website-files.com/5c97e8c9de94e8a3480419a5/6959836988084dcbb9ac3605_Screenshot%202026-01-03%20at%2012.58.19%E2%80%AFPM.png
layout: provider
modified: '2026-08-13'
name: Akkio
nav: Providers
network: true
overview: 'Akkio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Datasets API, Models API, Ad Analytics API, and 75 more. Tagged areas include Company, Ai Apps, Machine Learning, Predictive Analytics, and No-Code.


  The Akkio catalog on APIs.io includes 1 Spectral governance ruleset.


  Akkio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Akkio Plans Pricing
  plan_count: 1
  slug: akkio-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Akkio Rate Limits
  slug: akkio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Akkio API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 12
  slug: akkio-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.12
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 44.8
    developer_ergonomics: 66.1
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 55.1
  provenance:
    conformance: first-party
    contracts:
      callable: 2.6
      derived: 0
      marker_coverage: 97.4
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/akkio/akkio-2026-07-25T195516.png
security:
- kind: authentication
  name: Akkio Authentication
  slug: akkio-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Akkio Domain Security
  slug: akkio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Akkio Vulnerability Disclosure
  slug: akkio-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Akkio Trust Center
  slug: akkio-trust-center
  summary_line: SOC 2 Type 2, HIPAA
skill_count: 4
skills:
- name: Ask questions of Akkio data with Chat Explore
  slug: akkio-chat-explore
- name: Make predictions with an Akkio model
  slug: akkio-make-prediction
- name: Train an Akkio model with the async Training API
  slug: akkio-train-model-async
- name: Train an Akkio predictive model
  slug: akkio-train-model
slug: akkio
tags:
- Company
- Ai Apps
- Machine Learning
- Predictive Analytics
- No-Code
- Data Science
- Marketing
- Media
- Audience Modeling
- Predictions
website: https://www.akkio.com/
---
