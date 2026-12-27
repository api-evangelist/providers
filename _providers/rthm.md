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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rthm/plans/rthm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rthm-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rthm/llms/rthm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rthm-llms.txt
- group: agent
  href: https://artifacts.apis.io/rthm/well-known/rthm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rthm-well-known.yml
- group: other
  href: https://artifacts.apis.io/rthm/hosts/rthm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rthm-hosts.yml
- group: other
  href: https://artifacts.apis.io/rthm/vendors/rthm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rthm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rthm/security/rthm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rthm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rthm.com
- group: start
  title: ''
  type: Login
  url: https://www.rthm.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://www.rthm.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.rthm.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rthm.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rthm.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.rthm.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rthm.com/clinic
- group: other
  title: ''
  type: AITransparency
  url: https://www.rthm.com/legal/ai-beta-disclosure
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.rthm.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rthm.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/37493526
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RTHM_Health
- group: other
  title: ''
  type: X
  url: https://x.com/RTHM_Health
coverage:
  checked: '2026-12-23'
  detail: RTHM's own site (www.rthm.com and its full sitemap) and care.rthm.com carry no API, developer docs or spec; the only gated surfaces (community.rthm.com/mcp 401, /graphql) are the Mighty Networks community platform it rents, not an API RTHM publishes.
  evidence:
  - status: 200
    url: https://www.rthm.com/sitemap.xml
  - status: 200
    url: https://care.rthm.com/
  - status: 401
    url: https://community.rthm.com/mcp
  - status: 200
    url: https://community.rthm.com/.well-known/oauth-protected-resource
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'RTHM, Inc. is a San Francisco virtual care company for complex chronic illness — Long COVID, ME/CFS, POTS, MCAS and dysautonomia. It combines AI-driven health tracking with clinical expertise: a free patient platform and app, the paid RTHM Clinic membership, and RTHM Care, an insurance-covered care program in testing. RTHM publishes no public API or developer program; its patient community runs on a Mighty Networks tenant at community.rthm.com. Backed by Y Combinator.'
image: https://www.rthm.com/icon.png
layout: provider
modified: '2026-12-23'
name: RTHM
nav: Providers
network: true
overview: 'RTHM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Long COVID, and Chronic Illness.


  RTHM''s developer surface includes signup flow, support, engineering blog, pricing, YouTube channel, and 15 more developer resources.'
plans:
- name: RTHM Plans Pricing
  plan_count: 2
  slug: rthm-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RTHM Domain Security
  slug: rthm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rthm
tags:
- Company
- Healthcare
- Telehealth
- Long COVID
- Chronic Illness
- Digital Health
- Artificial Intelligence
website: https://www.rthm.com
---
