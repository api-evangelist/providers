---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/southlondonscientific-com/mcp/southlondonscientific-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/southlondonscientific-com-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/southlondonscientific-com/changelog/southlondonscientific-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/southlondonscientific-com-changelog.yml
- group: other
  href: https://artifacts.apis.io/southlondonscientific-com/hosts/southlondonscientific-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/southlondonscientific-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/southlondonscientific-com/packages/southlondonscientific-com-packages.yml
  title: ''
  type: SDKs
  url: packages/southlondonscientific-com-packages.yml
- group: build
  href: https://artifacts.apis.io/southlondonscientific-com/packages/southlondonscientific-com-packages.yml
  title: ''
  type: Packages
  url: packages/southlondonscientific-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/southlondonscientific
- group: auth
  href: https://artifacts.apis.io/southlondonscientific-com/security/southlondonscientific-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southlondonscientific-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://southlondonscientific.com/
- group: company
  title: ''
  type: Blog
  url: https://www.southlondonscientific.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.southlondonscientific.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.southlondonscientific.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.southlondonscientific.com/contact
- group: other
  href: https://artifacts.apis.io/southlondonscientific-com/privacy/southlondonscientific-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/southlondonscientific-com-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: No public developer portal or API reference pages were found on the company's website.
  evidence:
  - status: 404
    url: https://www.southlondonscientific.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-30'
description: South London Scientific is a UK‑based consultancy and open‑source tool provider focused on air‑quality data. It helps governments, researchers, campaigners and citizens turn air‑pollution measurements into actionable insights through products such as Clara, Argus, Pan, RHEA and Aeolus, and offers data pipelines, dashboards and evidence for policy and advocacy.
image: https://www.southlondonscientific.com/og-image.png
layout: provider
modified: '2026-10-30'
name: southlondonscientific-com
nav: Providers
network: true
overview: 'southlondonscientific-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Quality, Data, Consultancy, and Open Source.


  southlondonscientific-com''s developer surface includes changelog, engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/southlondonscientific-com/southlondonscientific-com-2026-11-03T143553.png
security:
- kind: authentication
  name: southlondonscientific-com Authentication
  slug: southlondonscientific-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: southlondonscientific-com Domain Security
  slug: southlondonscientific-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: southlondonscientific-com
tags:
- Company
- Air Quality
- Data
- Consultancy
- Open Source
website: https://southlondonscientific.com/
---
