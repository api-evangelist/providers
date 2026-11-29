---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/blueveta/plans/blueveta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blueveta-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blueveta/llms/blueveta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueveta-llms.txt
- group: other
  href: https://artifacts.apis.io/blueveta/hosts/blueveta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blueveta-hosts.yml
- group: other
  href: https://artifacts.apis.io/blueveta/vendors/blueveta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blueveta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blueveta.com/terms
- group: auth
  title: ''
  type: Security
  url: https://blueveta.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blueveta.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blueveta.com/pricing
- group: start
  title: ''
  type: Login
  url: https://blueveta.com/sign-in
- group: auth
  href: https://artifacts.apis.io/blueveta/security/blueveta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blueveta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blueveta/security/blueveta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blueveta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blueveta/security/blueveta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueveta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueveta.com/upright
- group: docs
  title: ''
  type: Documentation
  url: https://blueveta.com/upright
coverage:
  checked: '2026-11-25'
  detail: The documentation site at https://blueveta.com/upright returns HTML with extensive JavaScript and no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://blueveta.com/upright
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: BlueVeta Upright provides a product photo rotation detection API that determines whether an image is sideways or upside‑down and returns the correct orientation along with transformation instructions. The service claims over 95% accuracy on core rotation detection and maintains high performance across varied tilt angles. It is positioned as a developer‑friendly API with simple integration, offering a free tier and detailed documentation for quick start.
image: https://blueveta.com/og/og-home-collage.jpg
layout: provider
modified: '2026-11-25'
name: BlueVeta Upright
nav: Providers
network: true
overview: 'BlueVeta Upright is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photos, Orientation, Artificial Intelligence, and Image Processing.


  BlueVeta Upright''s developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: BlueVeta Upright Plans Pricing
  plan_count: 2
  slug: blueveta-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BlueVeta Upright Domain Security
  slug: blueveta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BlueVeta Upright Vulnerability Disclosure
  slug: blueveta-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BlueVeta Upright Trust Center
  slug: blueveta-trust-center
  summary_line: trust center published
slug: blueveta
tags:
- Company
- Photos
- Orientation
- Artificial Intelligence
- Image Processing
website: https://blueveta.com/upright
---
