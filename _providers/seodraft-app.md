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
api_count: 1
apis:
- description: API reference (no machine‑readable spec discovered)
  name: Seodraft API
  slug: seodraft-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/seodraft-app/plans/seodraft-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seodraft-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/seodraft-app/llms/seodraft-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seodraft-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/seodraft-app/well-known/seodraft-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seodraft-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/seodraft-app/hosts/seodraft-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seodraft-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/seodraft-app/vendors/seodraft-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seodraft-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seodraft.app/terms
- group: operate
  title: ''
  type: Support
  url: https://seodraft.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seodraft.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seodraft.app/pricing
- group: start
  title: ''
  type: Login
  url: https://seodraft.app/sign-in
- group: company
  title: ''
  type: Blog
  url: https://seodraft.app/blog
- group: auth
  href: https://artifacts.apis.io/seodraft-app/security/seodraft-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seodraft-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seodraft.app/
coverage:
  checked: '2026-11-24'
  detail: API reference page returns 404 and no machine‑readable spec was discovered.
  evidence:
  - status: 404
    url: https://api.seodraft.app/openapi.json
  - status: 404
    url: https://seodraft.app/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Seodraft provides an AI‑powered SEO automation platform that turns large language model outputs into actionable SEO drafts. Users can generate topic briefs, SERP analyses, evidence collections and rule‑based drafts for $9/month, helping marketers and content creators streamline optimization workflows.
image: https://seodraft.app/opengraph-image?d59907c038f86c42
layout: provider
modified: '2026-11-24'
name: seodraft
nav: Providers
network: true
overview: 'seodraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Automation, and Software-as-a-Service.


  seodraft''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: seodraft Plans Pricing
  plan_count: 1
  slug: seodraft-app-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: seodraft Domain Security
  slug: seodraft-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seodraft-app
tags:
- SEO
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
website: https://seodraft.app/
---
