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
- group: auth
  href: https://artifacts.apis.io/good-manufacturing-practices/security/good-manufacturing-practices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-manufacturing-practices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fda.gov/drugs/pharmaceutical-quality-resources/facts-about-current-good-manufacturing-practices-cgmps
coverage:
  checked: '2026-09-12'
  detail: 'Good Manufacturing Practices is a US FDA regulatory quality regime (21 CFR 210/211), not a vendor: the only host this record names is fda.gov, whose cGMP page serves human regulatory prose while /openapi.json, /llms.txt and every /.well-known/ path return the FDA 404 page — the agency''s own openFDA contracts are profiled separately under all/food-and-drug-administration.'
  evidence:
  - status: 200
    url: https://www.fda.gov/drugs/pharmaceutical-quality-resources/facts-about-current-good-manufacturing-practices-cgmps
  - status: 404
    url: https://www.fda.gov/openapi.json
  - status: 404
    url: https://www.fda.gov/.well-known/api-catalog
  - status: 404
    url: https://www.fda.gov/llms.txt
  reason: not-a-software-company
  state: none
created: '2025-01-01'
description: A system of processes, procedures, and documentation that ensures products are consistently produced and controlled according to quality standards, commonly used in pharmaceutical, food, and medical device manufacturing. Proper implementation reduces legal and operational risk while supporting audit readiness.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/good-manufacturing-practices.png
layout: provider
modified: '2026-09-12'
name: Good Manufacturing Practices
nav: Providers
network: true
overview: Good Manufacturing Practices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Manufacturing, Pharmaceuticals, Quality Assurance, and Regulatory.
random_paper: 29
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/good-manufacturing-practices/good-manufacturing-practices-2026-06-20T181957.png
security:
- kind: domain-security
  name: Good Manufacturing Practices Domain Security
  slug: good-manufacturing-practices-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: good-manufacturing-practices
tags:
- Compliance
- Manufacturing
- Pharmaceuticals
- Quality Assurance
- Regulatory
website: https://www.fda.gov/drugs/pharmaceutical-quality-resources/facts-about-current-good-manufacturing-practices-cgmps
---
