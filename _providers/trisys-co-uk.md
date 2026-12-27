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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/trisys-co-uk/llms/trisys-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trisys-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/trisys-co-uk/hosts/trisys-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trisys-co-uk-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.trisys.co.uk/
- group: build
  title: ''
  type: SDKs
  url: https://www.trisys.co.uk/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trisys.co.uk/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trisys.co.uk/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.trisys.co.uk/blog
- group: auth
  href: https://artifacts.apis.io/trisys-co-uk/security/trisys-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trisys-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trisys.co.uk/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://swagger.trisys.co.uk/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: TriSys Recruitment CRM Software, developed by Business Software Group, provides a market‑leading recruitment solution since 1994. It offers a cloud‑based CRM suite, browser extensions, mobile apps, Outlook add‑in, and API access for managing candidates, jobs, invoicing, and reporting. The platform serves over 1,000 companies and integrates with various enterprise tools.
image: https://irp.cdn-website.com//e608f3e6/dms3rep/multi/opt/t-300x300-1920w.png
layout: provider
modified: '2026-11-27'
name: TriSys
nav: Providers
network: true
overview: 'TriSys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, CRM, Software-as-a-Service, and Business Software Group.


  TriSys'' developer surface includes support, pricing, engineering blog, and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TriSys Domain Security
  slug: trisys-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trisys-co-uk
tags:
- Recruiting
- CRM
- Software-as-a-Service
- Business Software Group
website: https://trisys.co.uk/
---
