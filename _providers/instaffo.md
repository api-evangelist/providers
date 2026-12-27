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
api_count: 1
apis:
- description: Instaffo provides a recruiting platform API, but no public machine‑readable contract was found. Documentation is limited to pricing and product pages.
  name: Instaffo API
  slug: instaffo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/instaffo/plans/instaffo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instaffo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/instaffo/llms/instaffo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instaffo-llms.txt
- group: auth
  href: https://artifacts.apis.io/instaffo/well-known/instaffo-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instaffo-app-security.txt
- group: agent
  href: https://artifacts.apis.io/instaffo/well-known/instaffo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instaffo-well-known.yml
- group: other
  href: https://artifacts.apis.io/instaffo/hosts/instaffo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instaffo-hosts.yml
- group: other
  href: https://artifacts.apis.io/instaffo/vendors/instaffo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instaffo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instaffo.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instaffo.com/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instaffo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.instaffo.com/signin
- group: auth
  href: https://artifacts.apis.io/instaffo/security/instaffo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instaffo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.instaffo.com
coverage:
  checked: '2026-12-04'
  detail: Pricing page provides product info but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://www.instaffo.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Instaffo is a European recruiting platform that connects talent with companies through a curated marketplace. It offers AI‑driven matching, flexible sourcing, and workflow tools for employers, while providing free access for job seekers. The platform emphasizes data‑driven hiring, transparent pricing, and a strong community culture, aiming to become the go‑to recruiting solution across Europe by 2033.
image: https://cdn.prod.website-files.com/6512b77cccfff28952be74b8/6568e0dce1b0766ba5daaf49_home-de.jpg
layout: provider
modified: '2026-12-04'
name: Instaffo
nav: Providers
network: true
overview: 'Instaffo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Job Matching, ATS Integration, and AI Matching.


  Instaffo''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Instaffo Plans Pricing
  plan_count: 3
  slug: instaffo-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 20.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instaffo/instaffo-2026-12-08T220805.png
security:
- kind: domain-security
  name: Instaffo Domain Security
  slug: instaffo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: instaffo
tags:
- Recruiting
- Job Matching
- ATS Integration
- AI Matching
website: https://www.instaffo.com
---
