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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lifefuels/llms/lifefuels-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifefuels-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifefuels/well-known/lifefuels-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifefuels-well-known.yml
- group: other
  href: https://artifacts.apis.io/lifefuels/hosts/lifefuels-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifefuels-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifefuels/vendors/lifefuels-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifefuels-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkcirkul.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkcirkul.com/pages/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://drinkcirkul.com/pages/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/lifefuels/security/lifefuels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifefuels-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinkcirkul.com/
coverage:
  checked: '2026-12-05'
  detail: Provider's developer documentation is rendered via JavaScript and no machine‑readable contract could be retrieved.
  evidence:
  - status: 200
    url: https://drinkcirkul.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Cirkul offers a smart water bottle system that lets users customize their hydration with flavored cartridges. The platform provides APIs for managing user accounts, tracking water intake, and integrating with health apps. It focuses on sustainability by reducing single-use plastic bottles and encourages personalized drinking experiences.
image: https://drinkcirkul.com/cdn/shop/files/MRKTG_0108_25_Meta_Data_Image_Update-You-got-CirkulArtboard_1.jpg?v=1743101288
layout: provider
modified: '2026-12-05'
name: Cirkul
nav: Providers
network: true
overview: 'Cirkul is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Cirkul''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifefuels/lifefuels-2026-12-08T224635.png
security:
- kind: domain-security
  name: Cirkul Domain Security
  slug: lifefuels-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lifefuels
tags:
- Company
website: https://drinkcirkul.com/
---
