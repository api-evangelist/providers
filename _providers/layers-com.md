---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 6
  name: Layers Inc. Agentic Access
  operation_count: 183
  slug: layers-com-agentic-access
  summary_line: 183 operations · 103 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Ads surface (accounts, campaigns, adsets, ads).
  name: Layers Inc. Ads API
  slug: layers-com-ads-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Partner API key self-service (kill-switch).
  name: Layers Inc. API Keys API
  slug: layers-com-api-keys-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Approval policy + approve/reject flows.
  name: Layers Inc. Approval API
  slug: layers-com-approval-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Partner-readable audit trail.
  name: Layers Inc. Audit Log API
  slug: layers-com-audit-log-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Experiments an agent runs and decisions a studio member answers.
  name: Layers Inc. Command Center API
  slug: layers-com-command-center-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Generate and regenerate content.
  name: Layers Inc. Content API
  slug: layers-com-content-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Organization credit balance + plan gates.
  name: Layers Inc. Credits API
  slug: layers-com-credits-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: 'Reply policy per social account: off, review, or automatic.'
  name: Layers Inc. Engagement API
  slug: layers-com-engagement-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: GitHub App install + repo ingest.
  name: Layers Inc. GitHub API
  slug: layers-com-github-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Influencer persona management.
  name: Layers Inc. Influencers API
  slug: layers-com-influencers-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Async job polling + cancellation.
  name: Layers Inc. Jobs API
  slug: layers-com-jobs-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Project keyword bank (TikTok hashtag research).
  name: Layers Inc. Keywords API
  slug: layers-com-keywords-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: One-call project + app + influencer + content setup.
  name: Layers Inc. Marketing Bootstrap API
  slug: layers-com-marketing-bootstrap-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Upload + finalize media assets.
  name: Layers Inc. Media API
  slug: layers-com-media-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Spec metadata (OpenAPI document).
  name: Layers Inc. Metadata API
  slug: layers-com-metadata-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Organic + paid performance metrics.
  name: Layers Inc. Metrics API
  slug: layers-com-metrics-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Identify the calling key.
  name: Layers Inc. Organizations API
  slug: layers-com-organizations-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Per-customer workspaces.
  name: Layers Inc. Projects API
  slug: layers-com-projects-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Schedule, publish, cancel, reschedule.
  name: Layers Inc. Publishing API
  slug: layers-com-publishing-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Suggested actions for projects.
  name: Layers Inc. Recommendations API
  slug: layers-com-recommendations-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: SDK apps + install specs.
  name: Layers Inc. SDK Apps API
  slug: layers-com-sdk-apps-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Connect + manage social accounts.
  name: Layers Inc. Social Accounts API
  slug: layers-com-social-accounts-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: Events, conversions, Apple Ads attribution.
  name: Layers Inc. Telemetry API
  slug: layers-com-telemetry-api
- baseURL: https://api.layers.com
  baseurl_source: declared
  description: HMAC-signed event delivery.
  name: Layers Inc. Webhooks API
  slug: layers-com-webhooks-api
artifact_total: 44
asyncapis:
- description: ''
  name: Layers Com Webhooks
  slug: layers-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/layers-com/capabilities/layers-com-capability-edges.yml
  title: Layers Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/layers-com-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://layers.com/security-policy
- group: agent
  href: https://artifacts.apis.io/layers-com/agentic-access/layers-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/layers-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/layers-com/plans/layers-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layers-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/layers-com/rules/layers-com-rules.yml
  title: ''
  type: Spectral
  url: rules/layers-com-rules.yml
- group: design
  href: https://artifacts.apis.io/layers-com/json-ld/layers-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/layers-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/layers-com/vocabulary/layers-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/layers-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/layers-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/layers-com/asyncapi/layers-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/layers-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/layers-com/data-model/layers-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/layers-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/layers-com/cli/layers-com-cli.yml
  title: ''
  type: CLI
  url: cli/layers-com-cli.yml
- group: design
  href: https://artifacts.apis.io/layers-com/conventions/layers-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/layers-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/layers-com/conventions/layers-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/layers-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/layers-com/authentication/layers-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layers-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/layers-com/errors/layers-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/layers-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/layers-com/conformance/layers-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layers-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layers-com/llms/layers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layers-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/layers-com/well-known/layers-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/layers-com-security.txt
- group: auth
  href: https://artifacts.apis.io/layers-com/well-known/layers-com-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/layers-com-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/layers-com/well-known/layers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/layers-com/hosts/layers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/layers-com/vendors/layers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layers-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.layers.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/layers
- group: start
  title: ''
  type: GettingStarted
  url: https://layers.com/docs/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/layers-com/security/layers-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/layers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/layers-com/security/layers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://layers.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://layers.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://layers.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layers.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layers.com/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/layers/mcp
created: '2026-11-15'
description: Layers Inc. builds an AI‑powered marketing platform that turns developers’ code into customers. Founded by former Snap engineers, Layers automates ad creation, distribution, and optimization across platforms like TikTok, Instagram, Meta, and Google. The service connects to GitHub, analyzes apps, recommends marketing “layers,” and executes campaigns, offering a CMO‑like agent named Elle. It targets indie hackers, mobile app builders, and SaaS founders who want growth without handling marketing themselves.
image: https://layers.com/og-image.png?v=5
json_schemas:
- name: MarketingBootstrapRequestSchema
  property_count: 6
  slug: layers-com-marketing-bootstrap-request-schema
- name: PartnerCreditsSchema
  property_count: 13
  slug: layers-com-partner-credits-schema
- name: PartnerExperimentCreateRequestSchema
  property_count: 26
  slug: layers-com-partner-experiment-create-request-schema
- name: PartnerExperimentUpdateRequestSchema
  property_count: 25
  slug: layers-com-partner-experiment-update-request-schema
- name: PartnerPendingActionSchemaOutput
  property_count: 19
  slug: layers-com-partner-pending-action-schema-output
- name: WebhookEndpointPublicSchemaOutput
  property_count: 15
  slug: layers-com-webhook-endpoint-public-schema-output
jsonld:
- class_count: 120
  name: Layers Com Context
  property_count: 257
  slug: layers-com-context
layout: provider
modified: '2026-11-15'
name: Layers Inc.
nav: Providers
network: true
overview: 'Layers Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Ads API, API Keys API, Approval API, and 21 more. Tagged areas include Marketing, Artificial Intelligence, Software-as-a-Service, Mobile, and Indie.


  The Layers Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Layers Inc.''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: Layers Inc. Plans Pricing
  plan_count: 2
  slug: layers-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Layers Inc. API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 10
  slug: layers-com-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.99
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 75.5
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 26.2
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/layers-com/layers-com-2026-12-08T224046.png
security:
- kind: authentication
  name: Layers Inc. Authentication
  slug: layers-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Layers Inc. Domain Security
  slug: layers-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Layers Inc. Vulnerability Disclosure
  slug: layers-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: layers-com-create-ad-account-oauth
  slug: layers-com-create-ad-account-oauth
  url: https://artifacts.apis.io/layers-com/skills/layers-com-create-ad-account-oauth.md
- name: layers-com-create-and-fund-sub-organization
  slug: layers-com-create-and-fund-sub-organization
  url: https://artifacts.apis.io/layers-com/skills/layers-com-create-and-fund-sub-organization.md
- name: layers-com-create-and-test-webhook
  slug: layers-com-create-and-test-webhook
  url: https://artifacts.apis.io/layers-com/skills/layers-com-create-and-test-webhook.md
- name: layers-com-create-project-with-github-ingest
  slug: layers-com-create-project-with-github-ingest
  url: https://artifacts.apis.io/layers-com/skills/layers-com-create-project-with-github-ingest.md
- name: layers-com-upload-content
  slug: layers-com-upload-content
  url: https://artifacts.apis.io/layers-com/skills/layers-com-upload-content.md
- name: publish-content
  slug: publish-content
  url: https://artifacts.apis.io/layers-com/skills/publish-content.md
slug: layers-com
tags:
- Marketing
- Artificial Intelligence
- Software-as-a-Service
- Mobile
- Indie
website: https://layers.com/
---
