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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BioRender provides a cloud‑based platform for creating scientific figures and illustrations. The API documentation is hosted on the Help Center.
  name: BioRender API
  slug: biorender-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/biorender/plans/biorender-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biorender-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.biorender.com/
- group: agent
  href: https://artifacts.apis.io/biorender/llms/biorender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biorender-llms.txt
- group: agent
  href: https://artifacts.apis.io/biorender/well-known/biorender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biorender-well-known.yml
- group: other
  href: https://artifacts.apis.io/biorender/hosts/biorender-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biorender-hosts.yml
- group: other
  href: https://artifacts.apis.io/biorender/vendors/biorender-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biorender-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biorender.com/terms-of-service/terms-of-service-prior-to-jan-16-2026
- group: operate
  title: ''
  type: StatusPage
  url: https://biorender.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biorender.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.biorender.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.biorender.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.biorender.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.biorender.com/hc/en-gb/categories/18002234775325-Getting-Started-with-BioRender
- group: docs
  title: ''
  type: Documentation
  url: https://help.biorender.com/
- group: auth
  href: https://artifacts.apis.io/biorender/security/biorender-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/biorender-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/biorender/security/biorender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biorender-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biorender.com
coverage:
  checked: '2026-12-11'
  detail: API documentation pages return HTML shells with JavaScript and no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 200
    url: https://app.biorender.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: BioRender provides a cloud‑based platform that enables scientists and researchers to create professional scientific figures and illustrations quickly and without design expertise. The service offers a library of pre‑made icons, templates, and drag‑and‑drop tools tailored to biology, chemistry, and medicine, helping accelerate learning, discovery, and communication of science.
image: https://cdn.prod.website-files.com/621e6f1effebfe03881da9bd/69eb8c5a97ee86a360f18108_BioRender%20Opengraphs.jpg
layout: provider
modified: '2026-12-10'
name: BioRender
nav: Providers
network: true
overview: 'BioRender is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scientific Illustration, Software-as-a-Service, Biotechnology, and Research Tools.


  BioRender''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: BioRender Plans Pricing
  plan_count: 7
  slug: biorender-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 27.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BioRender Domain Security
  slug: biorender-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: BioRender Trust Center
  slug: biorender-trust-center
  summary_line: SOC 2
slug: biorender
tags:
- Company
- Scientific Illustration
- Software-as-a-Service
- Biotechnology
- Research Tools
website: https://www.biorender.com
---
