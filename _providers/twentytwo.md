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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/twentytwo/hosts/twentytwo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twentytwo-hosts.yml
- group: other
  href: https://artifacts.apis.io/twentytwo/vendors/twentytwo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/twentytwo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/twentytwo/security/twentytwo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twentytwo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.twentytwo.bio/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twentytwobio
coverage:
  checked: '2026-12-24'
  detail: www.twentytwo.bio is a single Next.js marketing page selling AI customer screening by demo request and announcing the company is joining LatchBio; /docs, /api, /openapi.json, /llms.txt and /.well-known/security.txt all 404 and its GitHub org twentytwobio has no public repositories.
  evidence:
  - status: 200
    url: https://www.twentytwo.bio/
  - status: 404
    url: https://www.twentytwo.bio/docs
  - status: 404
    url: https://www.twentytwo.bio/openapi.json
  - status: 404
    url: https://www.twentytwo.bio/llms.txt
  - status: 200
    url: https://github.com/twentytwobio
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TwentyTwo is a New York biosecurity startup backed by Y Combinator, building AI infrastructure for the bioeconomy. Its first module, Automated Customer Screening, uses AI agents and traditional data sources to gather background intelligence on customers of DNA synthesis and life-sciences providers with an audit trail; Functional Screening and Model Safeguards are listed as coming soon. The site announces that TwentyTwo is joining LatchBio. It publishes no public API or developer documentation.
layout: provider
modified: '2026-12-24'
name: TwentyTwo
nav: Providers
network: true
overview: TwentyTwo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biosecurity, Life Sciences, Biotechnology, and Artificial Intelligence.
plans:
- name: TwentyTwo Plans Pricing
  plan_count: 0
  slug: twentytwo-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: TwentyTwo Rate Limits
  slug: twentytwo-rate-limits
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TwentyTwo Domain Security
  slug: twentytwo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twentytwo
tags:
- Company
- Biosecurity
- Life Sciences
- Biotechnology
- Artificial Intelligence
- Screening
- Y Combinator
website: https://www.twentytwo.bio/
---
