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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/littletalespinner-com/plans/littletalespinner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/littletalespinner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/littletalespinner-com/llms/littletalespinner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/littletalespinner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/littletalespinner-com/well-known/littletalespinner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/littletalespinner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/littletalespinner-com/hosts/littletalespinner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/littletalespinner-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.littletalespinner.com/life-stories/pricing
- group: start
  title: ''
  type: Login
  url: https://littletalespinner.com/signin
- group: auth
  href: https://artifacts.apis.io/littletalespinner-com/security/littletalespinner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/littletalespinner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://littletalespinner.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://littletalespinner.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://littletalespinner.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://littletalespinner.com/contact-us
coverage:
  checked: '2026-11-17'
  detail: Provider's site offers no machine‑readable API spec and documentation is not publicly accessible.
  evidence:
  - status: 200
    url: https://littletalespinner.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: TaleSpinner offers personalized AI‑generated storybooks and keepsakes for children, families, and special occasions. Users provide names, memories, or themes, and the platform creates illustrated narratives that can be enjoyed digitally or printed as high‑quality books. The service includes life‑story memoirs, educational stories, gift‑focused tales, and corporate legacy projects, all crafted with AI‑driven text and image generation to preserve personal histories.
image: https://www.littletalespinner.com/og-image.png
layout: provider
modified: '2026-11-17'
name: TaleSpinner
nav: Providers
network: true
overview: 'TaleSpinner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Storytelling, Personalized, and Books.


  TaleSpinner''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: TaleSpinner Plans Pricing
  plan_count: 2
  slug: littletalespinner-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/littletalespinner-com/littletalespinner-com-2026-12-08T224941.png
security:
- kind: domain-security
  name: TaleSpinner Domain Security
  slug: littletalespinner-com-domain-security
  summary_line: TLSv1.3
slug: littletalespinner-com
tags:
- Company
- Artificial Intelligence
- Storytelling
- Personalized
- Books
website: https://littletalespinner.com/
---
