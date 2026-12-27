---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Hyperscience Agentic Access
  operation_count: 20
  slug: hyperscience-agentic-access
  summary_line: 20 operations · 4 acting
api_count: 1
apis:
- description: REST API for the Hypercell platform — submit documents, retrieve extraction results, manage flows and human-review queues. Each tenant receives its own base URL.
  name: Hyperscience REST API
  slug: rest
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Audit Logs API from Hyperscience — 3 operation(s) for audit logs.
  name: Hyperscience Audit Logs API
  slug: hyperscience-audit-logs-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Cases API from Hyperscience — 2 operation(s) for cases.
  name: Hyperscience Cases API
  slug: hyperscience-cases-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Documents API from Hyperscience — 2 operation(s) for documents.
  name: Hyperscience Documents API
  slug: hyperscience-documents-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Flow Runs API from Hyperscience — 2 operation(s) for flow runs.
  name: Hyperscience Flow Runs API
  slug: hyperscience-flow-runs-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Flows API from Hyperscience — 2 operation(s) for flows.
  name: Hyperscience Flows API
  slug: hyperscience-flows-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Layouts API from Hyperscience — 2 operation(s) for layouts.
  name: Hyperscience Layouts API
  slug: hyperscience-layouts-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Pages API from Hyperscience — 2 operation(s) for pages.
  name: Hyperscience Pages API
  slug: hyperscience-pages-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Submissions API from Hyperscience — 2 operation(s) for submissions.
  name: Hyperscience Submissions API
  slug: hyperscience-submissions-api
- baseURL: https://<tenant>.hyperscience.net
  baseurl_source: declared
  description: The Version API from Hyperscience — 1 operation(s) for version.
  name: Hyperscience Version API
  slug: hyperscience-version-api
artifact_total: 30
collections:
- collection_type: open
  name: Hyperscience Audit Logs API
  slug: open-hyperscience-audit-logs-api
- collection_type: open
  name: Hyperscience Audit Logs Cases API
  slug: open-hyperscience-cases-api
- collection_type: open
  name: Hyperscience Audit Logs Documents API
  slug: open-hyperscience-documents-api
- collection_type: open
  name: Hyperscience Audit Logs Flow Runs API
  slug: open-hyperscience-flow-runs-api
- collection_type: open
  name: Hyperscience Audit Logs Flows API
  slug: open-hyperscience-flows-api
- collection_type: open
  name: Hyperscience Audit Logs Layouts API
  slug: open-hyperscience-layouts-api
- collection_type: open
  name: Hyperscience Audit Logs Pages API
  slug: open-hyperscience-pages-api
- collection_type: open
  name: Hyperscience Audit Logs Submissions API
  slug: open-hyperscience-submissions-api
- collection_type: open
  name: Hyperscience Audit Logs Version API
  slug: open-hyperscience-version-api
- collection_type: open
  name: Hyperscience API
  slug: open-hyperscience
common:
- group: agent
  href: https://artifacts.apis.io/hyperscience/agentic-access/hyperscience-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperscience-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperscience/security/hyperscience-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hyperscience-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hyperscience/security/hyperscience-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hyperscience-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hyperscience/security/hyperscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperscience-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperscience/authentication/hyperscience-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperscience-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hyperscience/scopes/hyperscience-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hyperscience-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyperscience
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperscience
- group: company
  title: ''
  type: Website
  url: https://www.hyperscience.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hyperscience.ai/contact/
- group: auth
  title: ''
  type: SecurityAndCompliance
  url: https://www.hyperscience.ai/security/
- group: commercial
  href: https://artifacts.apis.io/hyperscience/plans/hyperscience-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperscience-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperscience/rate-limits/hyperscience-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperscience-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperscience/finops/hyperscience-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperscience-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.hyperscience.ai/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://hyperscience.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.hyperscience.ai/blog/
- group: other
  href: https://artifacts.apis.io/hyperscience/compliance/hyperscience-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hyperscience-compliance.yml
created: '2026-05-08'
description: Hyperscience provides enterprise-grade intelligent document processing (IDP) via the Hypercell platform. Capabilities include automated extraction, classification, GenAI processing, human-in-the-loop validation, and industry/use-case specific products (Hypercell for Freight Pay, GenAI, SNAP). Hyperscience exposes a REST API and a Flows SDK to its customers. FedRAMP High authorised; deployed in cloud and on-premises configurations.
finops:
- has_sources: true
  method: generated
  name: Hyperscience Finops
  primary_unit: contract-year
  service_category: Enterprise IDP
  slug: hyperscience-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperscience.png
layout: provider
modified: '2026-05-08'
name: Hyperscience
nav: Providers
network: true
overview: 'Hyperscience publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit Logs API, Cases API, Documents API, and 7 more. Tagged areas include Artificial Intelligence, Document AI, Intelligent Document Processing, Enterprise, and Automation.


  The Hyperscience catalog on APIs.io includes 1 Spectral governance ruleset.


  Hyperscience''s developer surface includes authentication, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Hyperscience Plans Pricing
  plan_count: 4
  slug: hyperscience-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Hyperscience Rate Limits
  slug: hyperscience-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Hyperscience API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: hyperscience-rules
scopes:
- name: Hyperscience Scopes
  scope_count: 0
  slug: hyperscience-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 17.9
      score: 31.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 45.3
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperscience/hyperscience-2026-06-20T183049.png
security:
- kind: authentication
  name: Hyperscience Authentication
  slug: hyperscience-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Hyperscience Domain Security
  slug: hyperscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hyperscience Vulnerability Disclosure
  slug: hyperscience-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Hyperscience Trust Center
  slug: hyperscience-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
slug: hyperscience
tags:
- Artificial Intelligence
- Document AI
- Intelligent Document Processing
- Enterprise
- Automation
- Generative AI
- FedRAMP
website: https://www.hyperscience.ai/
---
