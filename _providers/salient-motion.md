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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via markdown pages; no machine‑readable OpenAPI/GraphQL spec was found.
  name: Salient Motion API
  slug: salient-motion-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/salient-motion/llms/salient-motion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salient-motion-llms.txt
- group: agent
  href: https://artifacts.apis.io/salient-motion/well-known/salient-motion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salient-motion-well-known.yml
- group: other
  href: https://artifacts.apis.io/salient-motion/hosts/salient-motion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salient-motion-hosts.yml
- group: other
  href: https://artifacts.apis.io/salient-motion/vendors/salient-motion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salient-motion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salientmotion.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salientmotion.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://salientmotion.com/blog/forbes-30-under-30-vishaal-mali
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salientmotion.com/products/dust-devil/quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salientmotion.com/
- group: auth
  href: https://artifacts.apis.io/salient-motion/security/salient-motion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salient-motion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salientmotion.com
coverage:
  checked: '2026-12-21'
  detail: Documentation is available as markdown but no OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.salientmotion.com/salient-motion-wiki.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Salient Motion designs and manufactures critical actuation systems for commercial aviation and defense. Their in‑house motion control expertise spans software and hardware, enabling faster certification, reduced lead times, and cost savings compared to legacy suppliers. Based in Southern California, they serve OEMs and MROs with modular, certified actuator solutions.
image: https://cdn.prod.website-files.com/684ca0e4a9150c4ef5680ee8/684ea1bb0a030a4d11999d3b_OG.svg
layout: provider
modified: '2026-12-20'
name: Salient Motion
nav: Providers
network: true
overview: 'Salient Motion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Defense, Actuation, Manufacturing, and California.


  Salient Motion''s developer surface includes engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salient Motion Domain Security
  slug: salient-motion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salient-motion
tags:
- Aerospace
- Defense
- Actuation
- Manufacturing
- California
website: https://salientmotion.com
---
