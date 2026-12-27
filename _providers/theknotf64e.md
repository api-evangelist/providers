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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/theknotf64e/well-known/theknotf64e-tkww-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theknotf64e-tkww-security.txt
- group: agent
  href: https://artifacts.apis.io/theknotf64e/well-known/theknotf64e-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theknotf64e-well-known.yml
- group: other
  href: https://artifacts.apis.io/theknotf64e/hosts/theknotf64e-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theknotf64e-hosts.yml
- group: build
  href: https://artifacts.apis.io/theknotf64e/integrations/theknotf64e-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/theknotf64e-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/theknotf64e/security/theknotf64e-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theknotf64e-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theknotww.com/
- group: company
  title: ''
  type: About
  url: https://www.theknotww.com/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.theknotww.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.theknotww.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theknotww.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theknotww.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tkww
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-knot-worldwide/
created: '2026-12-23'
description: The Knot Worldwide is a global wedding and life-milestones media and marketplace company whose brands include The Knot, WeddingWire, The Bump, The Bash, Simply Eloped, WeddingPro, Hitched (UK), Bodas.net, Bodas.com.mx, Matrimonio.com, Mariages.net, Casamentos.com.br and Casamentos.pt. Its sites help couples and families plan weddings and events, discover and book local vendors, and give wedding and event professionals marketing and lead-generation tools. No public developer API is advertised on its corporate site.
image: https://framerusercontent.com/assets/FtWYx6VdQBbhsogX5woYG39bk.png
layout: provider
modified: '2026-12-24'
name: The Knot Worldwide
nav: Providers
network: true
overview: The Knot Worldwide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weddings, Marketplace, Media, and Event Planning.
random_paper: 34
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 14.3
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Knot Worldwide Domain Security
  slug: theknotf64e-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theknotf64e
tags:
- Company
- Weddings
- Marketplace
- Media
- Event Planning
- Consumer
- Vendors
website: https://www.theknotww.com/
---
