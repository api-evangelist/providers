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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides SEO heatmap visualizations via Google Search Console data.
  name: SEO Heatmap API
  slug: seo-heatmap-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getseoheatmap-com/llms/getseoheatmap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getseoheatmap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getseoheatmap-com/well-known/getseoheatmap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getseoheatmap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getseoheatmap-com/hosts/getseoheatmap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getseoheatmap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getseoheatmap-com/vendors/getseoheatmap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getseoheatmap-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getseoheatmap.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.getseoheatmap.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getseoheatmap.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getseoheatmap.com/pricing
- group: auth
  href: https://artifacts.apis.io/getseoheatmap-com/security/getseoheatmap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getseoheatmap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getseoheatmap.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.getseoheatmap.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: SEO Heatmap is a free web application that visualizes Google Search Console performance as a color‑coded heatmap of every page, month by month. It lets users identify fast‑wins, content that needs refreshing, and trending pages without manual formulas, and supports export to Google Sheets or Excel and AI queries via Claude and ChatGPT.
image: https://www.getseoheatmap.com/Free-SEO-Heatmap.webp
layout: provider
modified: '2026-11-10'
name: SEO Heatmap
nav: Providers
network: true
overview: 'SEO Heatmap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Heatmap, Google Search Console, Reporting, and Export.


  SEO Heatmap''s developer surface includes signup flow, pricing, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getseoheatmap-com/getseoheatmap-com-2026-12-08T212200.png
security:
- kind: domain-security
  name: SEO Heatmap Domain Security
  slug: getseoheatmap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getseoheatmap-com
tags:
- SEO
- Heatmap
- Google Search Console
- Reporting
- Export
- Dashboards
website: https://getseoheatmap.com/
---
