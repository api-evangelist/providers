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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Documentation for Sigil's branding guides and services, as listed on the Guides page.
  name: Sigil Guides API
  slug: sigil-guides-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sigilbrandstudio-com/llms/sigilbrandstudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigilbrandstudio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sigilbrandstudio-com/hosts/sigilbrandstudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigilbrandstudio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigilbrandstudio-com/vendors/sigilbrandstudio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigilbrandstudio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigilbrandstudio.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigilbrandstudio.com/legal/privacy
- group: other
  title: ''
  type: Leadership
  url: https://sigilbrandstudio.com/team
- group: docs
  title: ''
  type: Documentation
  url: https://sigilbrandstudio.com/guides
- group: auth
  href: https://artifacts.apis.io/sigilbrandstudio-com/security/sigilbrandstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigilbrandstudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigilbrandstudio.com/
coverage:
  detail: No machine‑readable API specification was found on the provider's docs or API hosts.
  evidence:
  - status: 200
    url: https://sigilbrandstudio.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sigil is a brand identity studio that helps businesses create distinctive visual and verbal brand elements. Through a free brand review, they assess a company’s current branding and provide actionable recommendations. Clients can purchase detailed brand briefs, including logo systems, custom typefaces, color palettes, imagery, motion, and voice guidelines. The service emphasizes a quick turnaround, with briefs delivered within a day of payment, and ensures privacy by deleting client documents after 30 days.
image: https://sigilbrandstudio.com/share-card.png?v=20261023
layout: provider
modified: '2026-11-24'
name: Sigil
nav: Providers
network: true
overview: 'Sigil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Branding, Design, Marketing, Creative, and Studio.


  Sigil''s developer surface includes documentation and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Sigil Domain Security
  slug: sigilbrandstudio-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sigilbrandstudio-com
tags:
- Branding
- Design
- Marketing
- Creative
- Studio
website: https://sigilbrandstudio.com/
---
