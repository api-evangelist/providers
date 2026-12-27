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
  href: https://artifacts.apis.io/rejuvenation-technologies-inc/hosts/rejuvenation-technologies-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rejuvenation-technologies-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/rejuvenation-technologies-inc/vendors/rejuvenation-technologies-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rejuvenation-technologies-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rejuvenation-technologies-inc/security/rejuvenation-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rejuvenation-technologies-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rejuvenationtech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rejuvenationtech.com/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rejuvenationtech.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Rejuvenation Technologies is a preclinical telomere-extension drug developer whose only web property is a WordPress marketing site (science, trials, team, publications, contact form); the only JSON surface is the default WordPress wp-json CMS endpoint, and there is no docs host, api host (api.rejuvenationtech.com does not resolve), llms.txt or contract.
  evidence:
  - status: 200
    url: https://www.rejuvenationtech.com/
  - status: 404
    url: https://www.rejuvenationtech.com/llms.txt
  - status: 200
    url: https://rejuvenationtech.com/privacy-policy/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Rejuvenation Technologies Inc. (RTI) is a Y Combinator-backed biotechnology company developing therapeutic telomere extension: modified mRNA delivered by proprietary lipid nanoparticles temporarily activates telomerase to lengthen telomeres in specific cells, targeting pulmonary fibrosis, chronic liver disease and bone marrow failure (TeloAT2, TeloHep, TeloHSC), with Phase I trials planned in Australia. It is a drug-development company and publishes no public API or developer program; its website is a WordPress marketing site.'
layout: provider
modified: '2026-12-23'
name: Rejuvenation Technologies Inc.
nav: Providers
network: true
overview: Rejuvenation Technologies Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Telomeres, mRNA Therapeutics, and Longevity.
random_paper: 34
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rejuvenation Technologies Inc. Domain Security
  slug: rejuvenation-technologies-inc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rejuvenation-technologies-inc
tags:
- Company
- Biotechnology
- Telomeres
- mRNA Therapeutics
- Longevity
- Clinical Trials
- Telomere Therapy
- Gene Therapy
- Aging Medicine
- Reagents
website: https://www.rejuvenationtech.com/
---
