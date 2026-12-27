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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Adopets Agentic Access
  operation_count: 8
  slug: adopets-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 3
apis:
- baseURL: https://service.api.dev.adopets.app
  baseurl_source: declared
  description: Create and manage adoption payment requests
  name: Adopets Payment Request API
  slug: adopets-payment-request-api
- baseURL: https://service.api.dev.adopets.app
  baseurl_source: declared
  description: Retrieve and refund payment transactions
  name: Adopets Payment Transaction API
  slug: adopets-payment-transaction-api
- baseURL: https://service.api.dev.adopets.app
  baseurl_source: declared
  description: Connect/disconnect an external system user and obtain a session token
  name: Adopets System Auth API
  slug: adopets-system-auth-api
arazzos:
- description: Connect an external system user, create an adoption payment request with line items, then retrieve it to confirm status. Grounded in real operationIds from the Adopets External API.
  name: Create and collect an adoption payment (Adopets External API)
  slug: adopets-create-adoption-payment
- description: Connect a staff user, look up a payment transaction by uuid, then issue a refund. Grounded in real operationIds from the Adopets External API.
  name: Refund an adoption payment transaction (Adopets External API)
  slug: adopets-refund-transaction
artifact_total: 14
collections:
- collection_type: open
  name: Adopets External payment-request API
  slug: open-adopets-payment-request-api
- collection_type: open
  name: Adopets External payment-request payment-transaction API
  slug: open-adopets-payment-transaction-api
- collection_type: open
  name: Adopets External payment-request system-auth API
  slug: open-adopets-system-auth-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.adopets.com/blog/
- group: company
  title: ''
  type: Website
  url: https://adopets.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.adopets.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.adopets.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.adopets.com/
- group: build
  title: ''
  type: Postman
  url: https://developers.adopets.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adopets
- group: other
  href: https://artifacts.apis.io/adopets/overlays/adopets-external-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adopets-external-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/adopets/authentication/adopets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adopets-authentication.yml
- group: design
  href: https://artifacts.apis.io/adopets/conventions/adopets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adopets-conventions.yml
- group: design
  href: https://artifacts.apis.io/adopets/errors/adopets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adopets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adopets/data-model/adopets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adopets-data-model.yml
- group: agent
  href: https://artifacts.apis.io/adopets/mcp/adopets-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/adopets-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adopets/agentic-access/adopets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adopets-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adopets/security/adopets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adopets-domain-security.yml
- group: design
  href: https://artifacts.apis.io/adopets/conformance/adopets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adopets-conformance.yml
- group: start
  href: https://artifacts.apis.io/adopets/sandbox/adopets-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/adopets-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/adopets/llms/adopets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adopets-llms.txt
- group: agent
  href: https://artifacts.apis.io/adopets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adopets/arazzo/adopets-create-adoption-payment.yml
  title: Create and collect an adoption payment
  type: Arazzo
  url: arazzo/adopets-create-adoption-payment.yml
- group: design
  href: https://artifacts.apis.io/adopets/arazzo/adopets-refund-transaction.yml
  title: Refund an adoption payment transaction
  type: Arazzo
  url: arazzo/adopets-refund-transaction.yml
created: '2026-07-17'
description: Adopets is an Adoption Management System (AMS) for animal shelters and rescues that streamlines the entire pet adoption process — online and in-person applications, approval and team collaboration workflows, digital kennel cards with QR codes, secure payment processing for adoption fees, licenses, products and donations, daily reporting and dashboards, and post-adoption communication. Backed by Techstars. Adopets exposes an External API (documented as a public Postman collection) that lets partner systems connect staff users and create, retrieve, change, cancel, and refund adoption payment requests and transactions on behalf of an organization, authenticated with an organization API key plus a per-session JWT bearer token.
image: https://avatars.githubusercontent.com/u/19703738?v=4
layout: provider
modified: '2026-10-06'
name: Adopets
nav: Providers
network: true
overview: 'Adopets is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Payment Request API, Payment Transaction API, and System Auth API. Tagged areas include Pet Adoption, Animal Welfare, Shelters and Rescues, Adoption Management, and Payments.


  The Adopets catalog on APIs.io includes 1 Spectral governance ruleset.


  Adopets'' developer surface includes engineering blog, documentation, API reference, authentication, sandbox, and 16 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Adopets API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: adopets-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 17.2
    developer_ergonomics: 52.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adopets/adopets-2026-07-25T181658.png
security:
- kind: authentication
  name: Adopets Authentication
  slug: adopets-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Adopets Domain Security
  slug: adopets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Collect an adoption payment with Adopets
  slug: adopets-collect-adoption-payment
  url: https://artifacts.apis.io/adopets/skills/adopets-collect-adoption-payment.md
- name: Refund an adoption payment with Adopets
  slug: adopets-refund-transaction
  url: https://artifacts.apis.io/adopets/skills/adopets-refund-transaction.md
slug: adopets
tags:
- Pet Adoption
- Animal Welfare
- Shelters and Rescues
- Adoption Management
- Payments
- Nonprofit Technology
- Software-as-a-Service
- Company
website: https://adopets.com/
---
