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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.pcisecuritystandards.org/rss.xml
- group: auth
  href: https://artifacts.apis.io/pci-compliance/security/pci-compliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pci-compliance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pcisecuritystandards.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pcisecuritystandards.org/document_library
- group: start
  title: ''
  type: Portal
  url: https://programs.pcissc.org/
created: '2025'
description: Payment Card Industry Data Security Standard (PCI DSS) is a set of security standards designed to ensure that all companies that accept, process, store or transmit credit card information maintain a secure environment. It plays a critical role in protecting organizational assets and maintaining a strong security posture. The PCI Security Standards Council does not currently publish a public REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pci-compliance.png
layout: provider
modified: '2026-10-06'
name: PCI Compliance
nav: Providers
network: true
overview: 'PCI Compliance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Data Protection, Payment Processing, and Security.


  PCI Compliance''s developer surface includes documentation, developer portal, and 3 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 7.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pci-compliance/pci-compliance-2026-06-20T191513.png
security:
- kind: domain-security
  name: PCI Compliance Domain Security
  slug: pci-compliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pci-compliance
tags:
- Compliance
- Data Protection
- Payment Processing
- Security
website: https://www.pcisecuritystandards.org/
---
