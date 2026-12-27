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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/openbiome/hosts/openbiome-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openbiome-hosts.yml
- group: other
  href: https://artifacts.apis.io/openbiome/vendors/openbiome-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openbiome-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://openbiome.org/
- group: auth
  href: https://artifacts.apis.io/openbiome/security/openbiome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbiome-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://openbiome.org/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://openbiome.org/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openbiome.org/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://openbiome.org/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openbiome
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openbiome
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OpenBiome-MHRI
coverage:
  checked: '2026-12-23'
  detail: OpenBiome Foundation is a nonprofit microbiome-therapy foundation whose WordPress site at openbiome.org has no developer, API or documentation section (llms.txt 404, api.openbiome.org does not resolve), and its GitHub org holds only 2020-2021 research modelling code.
  evidence:
  - status: 200
    url: https://openbiome.org/
  - status: 404
    url: https://openbiome.org/llms.txt
  - status: 200
    url: https://github.com/openbiome
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OpenBiome Foundation provides microbiome therapies, primarily investigational fecal microbiota transplantation (FMT) for Clostridioides difficile (C. diff), to clinicians, scientists, and healthcare systems. It expands patient access to these treatments and supports research and infrastructure for microbiome‑directed therapies.
layout: provider
modified: '2026-12-23'
name: OpenBiome Foundation
nav: Providers
network: true
overview: 'OpenBiome Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Microbiome Therapy, Fecal Microbiota Transplantation, C. diff Treatment, and Healthcare Systems.


  OpenBiome Foundation''s developer surface includes support, YouTube channel, and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 37.5
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenBiome Foundation Domain Security
  slug: openbiome-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openbiome
tags:
- Microbiome Therapy
- Fecal Microbiota Transplantation
- C. diff Treatment
- Healthcare Systems
website: https://openbiome.org/
---
