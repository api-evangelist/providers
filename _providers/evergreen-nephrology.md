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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/evergreen-nephrology/hosts/evergreen-nephrology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evergreen-nephrology-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.egneph.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.egneph.com/
- group: company
  title: ''
  type: Newsroom
  url: https://egneph.com/news/purposeful-growth-at-evergreen/
- group: company
  title: ''
  type: Blog
  url: https://egneph.com/about-us/blog/
- group: auth
  href: https://artifacts.apis.io/evergreen-nephrology/security/evergreen-nephrology-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evergreen-nephrology-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evergreen-nephrology/security/evergreen-nephrology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergreen-nephrology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://egneph.com
- group: company
  title: ''
  type: Website
  url: https://egneph.com
- group: company
  title: ''
  type: AboutUs
  url: https://egneph.com/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://egneph.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://egneph.com/terms-of-service-and-use/
- group: operate
  title: ''
  type: Contact
  url: https://egneph.com/contact-us/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://egneph.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Evergreen Nephrology is a healthcare provider specializing in kidney disease management and treatment. The company offers comprehensive nephrology services, including patient diagnostics, chronic kidney disease monitoring, dialysis coordination, and specialist consultations. Through its network of clinics and telehealth platforms, Evergreen Nephrology aims to improve patient outcomes and support renal health education. It collaborates with hospitals, insurers, and research institutions to advance kidney care and integrate innovative therapies.
image: https://egneph.com/wp-content/uploads/2025/05/Container.webp
layout: provider
modified: '2026-12-01'
name: Evergreen Nephrology
nav: Providers
network: true
overview: 'Evergreen Nephrology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Nephrology, Kidney, Medical Services, and Telehealth.


  Evergreen Nephrology''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 12.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evergreen Nephrology Domain Security
  slug: evergreen-nephrology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Evergreen Nephrology Vulnerability Disclosure
  slug: evergreen-nephrology-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: evergreen-nephrology
tags:
- Healthcare
- Nephrology
- Kidney
- Medical Services
- Telehealth
website: https://egneph.com
---
