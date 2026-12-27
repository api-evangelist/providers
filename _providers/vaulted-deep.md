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
- group: auth
  href: https://artifacts.apis.io/vaulted-deep/security/vaulted-deep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaulted-deep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaulteddeep.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaulteddeep.com/privacy-cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vaulted-deep
- group: company
  title: ''
  type: Twitter
  url: https://x.com/VaultedDeep
- group: agent
  href: https://artifacts.apis.io/vaulted-deep/llms/vaulted-deep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaulted-deep-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vaulted-deep/plans/vaulted-deep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vaulted-deep-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vaulted-deep/privacy/vaulted-deep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vaulted-deep-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: Vaulted Deep operates deep-well organic-waste injection sites, and its whole public surface is a three-page WordPress marketing site whose only machine-readable endpoint is the default wp-json CMS index - the AI-accelerated Site Development Platform it markets is internal tooling for developing its own wells, not a product with an API, and no api., docs. or developers. subdomain resolves in DNS.
  evidence:
  - status: 404
    url: https://vaulteddeep.com/openapi.json
  - status: 404
    url: https://vaulteddeep.com/llms.txt
  - status: 404
    url: https://vaulteddeep.com/.well-known/agent-card.json
  - status: 200
    url: https://vaulteddeep.com/wp-json/
  - status: 404
    url: https://api.github.com/orgs/vaulted-deep
  reason: not-a-software-company
  state: none
created: '2026-09-02'
description: Vaulted Deep is a permanent carbon removal and organic waste disposal company that injects carbon-filled organic waste — biosolids, agricultural byproducts and manure, and pulp and paper sludge — thousands of feet underground as a slurry, using patented geologic slurry sequestration technology adapted from oil and gas practice so the carbon is trapped permanently beneath impermeable rock. Spun out of Advantek Waste Management Services in 2023 and co-founded by Julia Reichelstein and Omar Abou-Sayed, it operates the Great Plains site in Hutchinson, Kansas and the Terminal Island site in Los Angeles, California, serving municipal wastewater utilities and agricultural operators while selling durable carbon removal credits to corporate buyers. It publishes no public API, SDK, or developer program.
image: https://vaulteddeep.com/wp-content/uploads/2026/08/Social-share.jpg
layout: provider
modified: '2026-09-02'
name: Vaulted Deep
nav: Providers
network: true
overview: Vaulted Deep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Removal, Climate, Waste Management, and Biosolids.
plans:
- name: Vaulted Deep Plans Pricing
  plan_count: 0
  slug: vaulted-deep-plans-pricing
random_paper: 16
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vaulted-deep/vaulted-deep-2026-10-11T131649.png
security:
- kind: domain-security
  name: Vaulted Deep Domain Security
  slug: vaulted-deep-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vaulted-deep
tags:
- Company
- Carbon Removal
- Climate
- Waste Management
- Biosolids
- Geologic Sequestration
- Sustainability
- Environment
website: https://vaulteddeep.com/
---
