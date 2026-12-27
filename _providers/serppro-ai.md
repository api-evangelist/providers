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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/serppro-ai/plans/serppro-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serppro-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/serppro-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/serppro-ai/llms/serppro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serppro-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/serppro-ai/well-known/serppro-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serppro-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/serppro-ai/hosts/serppro-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serppro-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/serppro-ai/vendors/serppro-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serppro-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/serppro-ai/security/serppro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serppro-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.serppro.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.serppro.ai/blog/
- group: start
  title: ''
  type: Login
  url: https://app.serppro.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.serppro.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.serppro.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.serppro.ai/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://app.serppro.ai/signup
coverage:
  checked: '2026-11-24'
  detail: Home page renders via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 301
    url: https://www.serppro.ai/openapi.json
  - status: 404
    url: https://www.serppro.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SERPpro is a link‑building platform that connects marketers with vetted publishers to secure editorial backlinks, guest posts, niche edits, and digital PR placements across industries such as SaaS, eCommerce, iGaming, real‑estate, and finance. The service offers transparent pricing, real‑traffic sites, dofollow permanent links, and white‑label solutions for agencies, with a focus on quality, authority, and compliance. Founded in 2026, SERPpro emphasizes transparency, real‑publisher verification, and AI‑assisted campaign management.
image: https://www.serppro.ai/images/og-default.jpg
layout: provider
modified: '2026-11-24'
name: SERPpro
nav: Providers
network: true
overview: 'SERPpro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Link Building, Marketing, and Digital-PR.


  SERPpro''s developer surface includes engineering blog, pricing, signup flow, and 11 more developer resources.'
plans:
- name: SERPpro Plans Pricing
  plan_count: 6
  slug: serppro-ai-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SERPpro Domain Security
  slug: serppro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serppro-ai
tags:
- Company
- SEO
- Link Building
- Marketing
- Digital-PR
website: https://www.serppro.ai/
---
