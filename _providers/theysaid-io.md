---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/theysaid-io/plans/theysaid-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theysaid-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.theysaid.io/security
- group: agent
  href: https://artifacts.apis.io/theysaid-io/llms/theysaid-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theysaid-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/theysaid-io/well-known/theysaid-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theysaid-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/theysaid-io/hosts/theysaid-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theysaid-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/theysaid-io/vendors/theysaid-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theysaid-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theysaid.io/terms
- group: auth
  title: ''
  type: Security
  url: https://www.theysaid.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theysaid.io/privacy
- group: auth
  href: https://artifacts.apis.io/theysaid-io/security/theysaid-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/theysaid-io-trust-center.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theysaid.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.theysaid.io/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.theysaid.io/contact
- group: auth
  href: https://artifacts.apis.io/theysaid-io/security/theysaid-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theysaid-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theysaid-io/security/theysaid-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theysaid-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theysaid.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.theysaid.io/api/mcp
  - status: 401
    url: https://ai.theysaid.io/api/mcp
  - status: 200
    url: https://theysaid.io/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: TheySaid provides an AI-powered platform for user testing and synthetic testers, enabling designers and product teams to evaluate designs, prototypes, and products with both real users and AI-generated feedback. The service offers actionable insights directly within existing development tools, helping accelerate iteration and improve user experience.
image: https://cdn.prod.website-files.com/668eeec9e813ea8b3d7706b7/6af5d344f91514eb5d8f08c0_og_home.jpg
layout: provider
modified: '2026-11-26'
name: TheySaid
nav: Providers
network: true
overview: 'TheySaid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, User Testing, Synthetic Testers, Product Design, and Feedback.


  TheySaid''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: TheySaid Plans Pricing
  plan_count: 2
  slug: theysaid-io-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TheySaid Domain Security
  slug: theysaid-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TheySaid Vulnerability Disclosure
  slug: theysaid-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TheySaid Trust Center
  slug: theysaid-io-trust-center
  summary_line: SOC 2, GDPR
slug: theysaid-io
tags:
- Artificial Intelligence
- User Testing
- Synthetic Testers
- Product Design
- Feedback
website: https://www.theysaid.io/
---
