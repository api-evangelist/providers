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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ravenphone-com/plans/ravenphone-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ravenphone-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ravenphone-com/hosts/ravenphone-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ravenphone-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/ravenphone-com/integrations/ravenphone-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ravenphone-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ravenphone-com/vendors/ravenphone-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ravenphone-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ravenphone-com/security/ravenphone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ravenphone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ravenphone.com/
- group: company
  title: ''
  type: About
  url: https://ravenphone.com/about-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://ravenphone.com/checkout/
- group: start
  title: ''
  type: SignUp
  url: https://ravenphone.com/waitlist/
- group: operate
  title: ''
  type: Support
  url: https://ravenphone.com/reach-out/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ravenphone.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ravenphone.com/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ravenphone.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ravenphone.com/privacy/
coverage:
  checked: '2026-12-23'
  detail: Raven (Sintem, Inc.) is a pre-launch consumer agent phone; ravenphone.com is a marketing, pre-order and waitlist site whose sitemap lists only the homepage, with no docs, developer, API reference or llms.txt, and the only api path (/api/, robots-disallowed) backs its own checkout form.
  evidence:
  - status: 200
    url: https://ravenphone.com/
  - status: 200
    url: https://ravenphone.com/sitemap.xml
  - status: 404
    url: https://ravenphone.com/llms.txt
  - status: 200
    url: https://ravenphone.com/checkout/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Raven, made by Sintem, Inc. (backed by Y Combinator), is building a phone rebuilt around agents: a physical device and cloud service where Raven''s own agents, plus third-party agents such as Codex and Claude, take work off the user''s hands -- handling email and calendar via connected Gmail and Google Calendar accounts, planning the day, taking notes from calls and conversations, building small apps on the phone and blocking social media. Each user gets a dedicated, isolated Raven instance in the cloud. The device is sold as a $199 pre-order including three months of membership, with shipping targeted for early Q2 2027. Raven publishes no public developer API, SDK or documentation.'
image: https://ravenphone.com/assets/raven-social-v2-95acc2e02601.png
layout: provider
modified: '2026-12-23'
name: Raven
nav: Providers
network: true
overview: 'Raven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Smartphones, AI Agents, and Personal Assistant.


  Raven''s developer surface includes pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Raven Plans Pricing
  plan_count: 2
  slug: ravenphone-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raven Domain Security
  slug: ravenphone-com-domain-security
  summary_line: TLSv1.3
slug: ravenphone-com
tags:
- Company
- Consumer Electronics
- Smartphones
- AI Agents
- Personal Assistant
- Y Combinator
website: https://ravenphone.com/
---
