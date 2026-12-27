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
  href: https://artifacts.apis.io/complementtherapeutics/llms/complementtherapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complementtherapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/complementtherapeutics/hosts/complementtherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complementtherapeutics-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.complementtx.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.complementtx.com/blog
- group: auth
  href: https://artifacts.apis.io/complementtherapeutics/security/complementtherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complementtherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.complementtx.com
- group: other
  href: https://artifacts.apis.io/complementtherapeutics/privacy/complementtherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complementtherapeutics-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.complementtx.com/mcp
  - status: 200
    url: https://www.complementtx.com
  - status: 403
    url: https://equityzen.com/company/complementtherapeutics
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Complement Therapeutics is a clinical-stage biotechnology company focused on developing precision therapies for complement-mediated diseases, including geographic atrophy, a form of age-related macular degeneration. The company advances novel treatments targeting the complement system, with a pipeline of programs and a dedicated scientific team.
image: https://irp.cdn-website.com/031fc6f5/dms3rep/multi/opt/close-up-view-of-mature-human-eye-with-data-illust-2026-01-06-00-42-35-utc-1920w.jpg
layout: provider
modified: '2026-10-09'
name: Complementtherapeutics
nav: Providers
network: true
overview: 'Complementtherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Clinical Stage, Complement System, Therapeutics, and Company.


  Complementtherapeutics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complementtherapeutics/complementtherapeutics-2026-11-03T125013.png
security:
- kind: domain-security
  name: Complementtherapeutics Domain Security
  slug: complementtherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: complementtherapeutics
tags:
- Biotechnology
- Clinical Stage
- Complement System
- Therapeutics
- Company
website: https://www.complementtx.com
---
