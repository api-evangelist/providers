---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Zest Agentic Access
  operation_count: 23
  slug: zest-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 1
apis:
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: OAuth 2.0 JWT-Bearer assertion grant. Exchange a partner-signed JWT for a short-lived bearer access token, then send that token in the Authorization header on every partner API call.
  name: Zest Authentication API
  slug: zest-authentication-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: Read-only access to the spaas-contract registry (templates, catalogs, primitives, samples) used to validate SPV-request `attributes`.
  name: Zest Contracts API
  slug: zest-contracts-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: Bulk-create investor records with partial-success semantics. Each row carries its own status / error envelope so a single bad row never fails the batch.
  name: Zest Investors API
  slug: zest-investors-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: Submit SPV creation requests, inspect their lifecycle, and cancel pending ones. SPV requests are reviewed by Zest admins and produce SPV materialisation on approval.
  name: Zest SPV Requests API
  slug: zest-spv-requests-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: Upload signed subscription forms (PDF or image) for partner-managed subscriptions. Files are streamed to private storage and referenced on the Bid.
  name: Zest Subscription Forms API
  slug: zest-subscription-forms-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: 'Upload wire-transfer receipts plus funding metadata. Strict order: a signed form must already be on record before fundings can be uploaded.'
  name: Zest Subscription Fundings API
  slug: zest-subscription-fundings-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: Create one or more subscriptions for a single SPV.
  name: Zest Subscriptions API
  slug: zest-subscriptions-api
- baseURL: https://public-api.zestequity.com
  baseurl_source: declared
  description: Service health and OpenAPI introspection endpoints.
  name: Zest System API
  slug: zest-system-api
artifact_total: 24
asyncapis:
- description: ''
  name: Zest Webhooks
  slug: zest-webhooks
collections:
- collection_type: open
  name: Zest equity public api Authentication API
  slug: open-zest-authentication-api
- collection_type: open
  name: Zest equity public api Authentication Contracts API
  slug: open-zest-contracts-api
- collection_type: open
  name: Zest equity public api Authentication Investors API
  slug: open-zest-investors-api
- collection_type: open
  name: Zest equity public api Authentication SPV Requests API
  slug: open-zest-spv-requests-api
- collection_type: open
  name: Zest equity public api Authentication Subscription Forms API
  slug: open-zest-subscription-forms-api
- collection_type: open
  name: Zest equity public api Authentication Subscription Fundings API
  slug: open-zest-subscription-fundings-api
- collection_type: open
  name: Zest equity public api Authentication Subscriptions API
  slug: open-zest-subscriptions-api
- collection_type: open
  name: Zest equity public api Authentication System API
  slug: open-zest-system-api
common:
- group: other
  href: https://artifacts.apis.io/zest/overlays/zest-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zest-openapi-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zestequity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zestequity.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zestequity.com/api-reference/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zestequity.com/quickstart
- group: agent
  href: https://artifacts.apis.io/zest/llms/zest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zest-llms.txt
- group: auth
  href: https://artifacts.apis.io/zest/authentication/zest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zest-authentication.yml
- group: design
  href: https://artifacts.apis.io/zest/conventions/zest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zest-conventions.yml
- group: design
  href: https://artifacts.apis.io/zest/conventions/zest-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zest-conventions.yml
- group: design
  href: https://artifacts.apis.io/zest/errors/zest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zest/lifecycle/zest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zest-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zest/changelog/zest-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zest-changelog.yml
- group: start
  href: https://artifacts.apis.io/zest/sandbox/zest-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zest-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zest/asyncapi/zest-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zest-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zest/mcp/zest-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zest/agentic-access/zest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zest-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zest/conformance/zest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zest-conformance.yml
- group: design
  href: https://artifacts.apis.io/zest/data-model/zest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zest-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zest/security/zest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zest-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zestequity
- group: company
  title: ''
  type: Blog
  url: https://www.zestequity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.zestequity.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.zestequity.com/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.zestequity.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://zestequity.com
- group: other
  href: https://artifacts.apis.io/zest/privacy/zest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zest-privacy-policy.yml
created: '2026-07-17'
description: 'Zest Equity is a DIFC/ADGM-based provider of digital infrastructure for private-market transactions across the Middle East and North Africa. Its SPV-as-a-Service (SPaaS) platform lets partners create Cayman/DIFC Special Purpose Vehicles, run FSRA-regulated escrow, and arrange private capital deals. The Zest Public API gives partners programmatic access to the core workflow: OAuth 2.0 JWT-Bearer authentication, contract-validated SPV creation requests, bulk investor onboarding, subscription processing (signed forms + funding receipts), and nine HMAC-SHA256-signed webhook lifecycle events, with Idempotency-Key support on write endpoints and a uniform error envelope.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zest.png
layout: provider
modified: '2026-07-21'
name: Zest
nav: Providers
network: true
overview: 'Zest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Contracts API, Investors API, and 5 more. Tagged areas include Company, SPV, Private Markets, Fintech, and Equity.


  The Zest catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zest''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Zest API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 5
  slug: zest-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.37
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 65.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zest/zest-2026-08-17T083101.png
security:
- kind: authentication
  name: Zest Authentication
  slug: zest-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Zest Domain Security
  slug: zest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a Zest SPV request
  slug: zest-create-spv-request
  url: https://artifacts.apis.io/zest/skills/zest-create-spv-request.md
- name: Onboard investors and record a Zest subscription
  slug: zest-onboard-investors-and-subscribe
  url: https://artifacts.apis.io/zest/skills/zest-onboard-investors-and-subscribe.md
- name: Verify and handle Zest webhooks
  slug: zest-verify-webhooks
  url: https://artifacts.apis.io/zest/skills/zest-verify-webhooks.md
slug: zest
tags:
- Company
- SPV
- Private Markets
- Fintech
- Equity
- Investor
- Escrow
- SPaaS
- MENA
website: https://zestequity.com
---
