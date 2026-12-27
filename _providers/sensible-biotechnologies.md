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
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sensible-biotechnologies/hosts/sensible-biotechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sensible-biotechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/sensible-biotechnologies/vendors/sensible-biotechnologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sensible-biotechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sensible-biotechnologies/security/sensible-biotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensible-biotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sensible.bio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensible.bio/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sensible.bio/legal/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Sensible is an mRNA therapeutics manufacturing biotech whose Webflow site (www.sensible.bio) carries only platform, news and legal pages, links no docs or developer host, and api.sensible.bio does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.sensible.bio/
  - status: 404
    url: https://www.sensible.bio/llms.txt
  - status: 200
    url: https://www.sensible.bio/legal/privacy-policy
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sensible Biotechnologies provides an integrated cell‑based platform that designs, engineers, and manufactures therapeutic mRNA. It offers AI‑driven sequence design, proprietary producer cell lines, and patented extraction technology to deliver high‑quality, immune‑silent mRNA for pre‑clinical and clinical programs. The company works with biotech partners to co‑develop or out‑license mRNA medicines and operates facilities in the United Kingdom, United States, and Slovakia.
image: https://cdn.prod.website-files.com/6a611b9ea3f6070f5e90ea6e/6abb9ea8d09eada0b84c3c22_sensible-og-image.jpg
layout: provider
modified: '2026-12-23'
name: Sensible Biotechnologies
nav: Providers
network: true
overview: Sensible Biotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include mRNA Therapeutics, Biotechnology, Manufacturing, AI Design, and cell‑based production.
plans:
- name: Sensible Biotechnologies Plans Pricing
  plan_count: 0
  slug: sensible-biotechnologies-plans-pricing
random_paper: 16
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sensible Biotechnologies Domain Security
  slug: sensible-biotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sensible-biotechnologies
tags:
- mRNA Therapeutics
- Biotechnology
- Manufacturing
- AI Design
- cell‑based production
- cGMP
- Partnerships
website: https://sensible.bio
---
