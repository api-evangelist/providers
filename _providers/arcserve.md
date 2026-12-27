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
  url: https://www.arcserve.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://arcserve.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.arcserve.com/Content/DocBookshelf.htm
- group: operate
  title: ''
  type: Support
  url: https://support.arcserve.com/
- group: company
  title: ''
  type: Blog
  url: https://www.arcserve.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arcserve.com/usage-based-pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.arcserve.com/free-trial-selection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcserve.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcserve.com/privacy-notice
- group: auth
  href: https://artifacts.apis.io/arcserve/security/arcserve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcserve-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/arcserve/terms/arcserve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcserve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcserve/privacy/arcserve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcserve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcserve/eligibility/arcserve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcserve-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arcserve/data-license/arcserve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcserve-data-license.yml
created: '2026-07-17'
description: Arcserve is a data protection, backup, and disaster recovery software vendor that helps organizations safeguard business-critical data across cloud, on-premises, and hybrid environments. Its Unified Data Protection (UDP) platform combines backup, replication, high availability, immutable storage, and AI-assisted ransomware detection, alongside SaaS Backup for cloud application data and Replication and High Availability (RHA) for continuous availability. Arcserve sells through MSPs, resellers, and direct channels with a usage-based pricing model. Programmatic surfaces are product-internal (a SOAP API for RHA scenario control and HTTP/PowerShell control of the UDP Console) rather than a public developer API program. This profile was surfaced as a portfolio company of Norwest Venture Partners and enriched by the API Evangelist pipeline.
image: https://www.arcserve.com/hubfs/Arcserve%20Standard%20Featured%20Image.png
layout: provider
modified: '2026-10-06'
name: Arcserve
nav: Providers
network: true
overview: 'Arcserve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Protection, Backup, Disaster Recovery, and Business Continuity.


  Arcserve''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance: null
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
screenshot: https://apis.io/screenshots/arcserve/arcserve-2026-07-25T201053.png
security:
- kind: domain-security
  name: Arcserve Domain Security
  slug: arcserve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arcserve
tags:
- Company
- Data Protection
- Backup
- Disaster Recovery
- Business Continuity
- Ransomware
- Immutable Storage
- SaaS Backup
- Data Resilience
website: https://arcserve.com
---
