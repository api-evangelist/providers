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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: APIs to process PDF reports and predict male fertility, including ML endpoints.
  name: Hera Fertility API
  slug: hera-fertility-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/herafertility-co/plans/herafertility-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/herafertility-co-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/herafertility-co/security/herafertility-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/herafertility-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/herafertility-co/conformance/herafertility-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/herafertility-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/herafertility-co/well-known/herafertility-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/herafertility-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/herafertility-co/hosts/herafertility-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/herafertility-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/herafertility-co/vendors/herafertility-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/herafertility-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://herafertility.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://herafertility.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://herafertility.co/pricing
- group: auth
  href: https://artifacts.apis.io/herafertility-co/security/herafertility-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/herafertility-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/herafertility-co/security/herafertility-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herafertility-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://herafertility.co/
- group: docs
  title: ''
  type: Documentation
  url: https://herafertility.co/developer
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://herafertility.co/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Hera Fertility is a marketplace offering at‑home and in‑lab male fertility testing services, including semen analysis, DNA fragmentation, and hormone panels. The platform provides AI‑powered analysis of results, a network of 700+ lab locations across the United States, and personalized insights for users. It also offers a developer API catalog (RFC 9727) and an MCP server for finding labs and pricing without authentication.
image: https://herafertility.co/hera-social-share.png
layout: provider
modified: '2026-11-11'
name: Hera Fertility
nav: Providers
network: true
overview: 'Hera Fertility is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fertility, Healthcare, Marketplace, and Male Health.


  Hera Fertility''s developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: Hera Fertility Plans Pricing
  plan_count: 1
  slug: herafertility-co-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 12.1
      score: 18.4
      weight: 0.15
    base: 15.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herafertility-co/herafertility-co-2026-12-08T214423.png
security:
- kind: domain-security
  name: Hera Fertility Domain Security
  slug: herafertility-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hera Fertility Vulnerability Disclosure
  slug: herafertility-co-vulnerability-disclosure
  summary_line: no policy recorded
slug: herafertility-co
tags:
- Fertility
- Healthcare
- Marketplace
- Male Health
website: https://herafertility.co/
---
