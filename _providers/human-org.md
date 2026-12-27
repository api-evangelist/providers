---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Human Agency services
  name: Human Agency API
  slug: human-agency-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/human-org/llms/human-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/human-org-llms.txt
- group: other
  href: https://artifacts.apis.io/human-org/hosts/human-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/human-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/human-org/vendors/human-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/human-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanagency.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humanagency.com/privacy
- group: auth
  href: https://artifacts.apis.io/human-org/security/human-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/human-org-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/human-org/security/human-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanagency.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: error
    url: https://api.humanagency.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Human Agency is a consulting and investment firm that helps businesses and creators harness artificial intelligence, marketing, technology, and design to expand human agency. They offer services ranging from performance marketing, branding, web development, AI solutions, and venture building, partnering with entrepreneurs and growth experts to launch and scale innovative companies. Their mission is to break barriers and enable meaningful impact through technology and creative problem solving.
image: https://cdn.prod.website-files.com/638e4daf8ec38d82076476c0/6a692b2351b369a1bd9495a3_HA%20HERO%201.png
layout: provider
modified: '2026-12-03'
name: Human Agency
nav: Providers
network: true
overview: Human Agency is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Technology, Artificial Intelligence, Business Services, and Content Production.
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-org/human-org-2026-12-08T215404.png
security:
- kind: domain-security
  name: Human Agency Domain Security
  slug: human-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Human Agency Trust Center
  slug: human-org-trust-center
  summary_line: trust center published
slug: human-org
tags:
- Marketing
- Technology
- Artificial Intelligence
- Business Services
- Content Production
- Web Development
website: https://www.humanagency.com/
---
