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
  url: https://www.baylorgenetics.com/feed/
- group: design
  href: https://artifacts.apis.io/baylor-genetics/conformance/baylor-genetics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/baylor-genetics-conformance.yml
- group: other
  href: https://artifacts.apis.io/baylor-genetics/hosts/baylor-genetics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baylor-genetics-hosts.yml
- group: other
  href: https://artifacts.apis.io/baylor-genetics/vendors/baylor-genetics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baylor-genetics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baylorgenetics.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baylorgenetics.com/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.baylorgenetics.com/plans/
- group: company
  title: ''
  type: Newsroom
  url: https://www.baylorgenetics.com/news/
- group: auth
  href: https://artifacts.apis.io/baylor-genetics/security/baylor-genetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baylor-genetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.baylorgenetics.com
- group: company
  title: ''
  type: Blog
  url: https://www.baylorgenetics.com/blog
- group: company
  title: ''
  type: About
  url: https://www.baylorgenetics.com/about
- group: commercial
  href: https://artifacts.apis.io/baylor-genetics/terms/baylor-genetics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baylor-genetics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baylor-genetics/privacy/baylor-genetics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baylor-genetics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baylor-genetics/eligibility/baylor-genetics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baylor-genetics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/baylor-genetics/data-license/baylor-genetics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baylor-genetics-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: The public website provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract despite extensive documentation pages.
  evidence:
  - status: 200
    url: https://www.baylorgenetics.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Baylor Genetics provides precision diagnostic testing and genomic sequencing services, leveraging nearly 50 years of experience in clinical genomics. The company offers whole genome, exome, RNA sequencing, and specialized assays, supporting clinicians with actionable insights and comprehensive reports. It serves healthcare providers, researchers, and patients worldwide, emphasizing innovation and data-driven care.
layout: provider
modified: '2026-10-06'
name: Baylor Genetics
nav: Providers
network: true
overview: 'Baylor Genetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Genetic Testing, Whole Genome Sequencing, Precision Diagnostics, and Clinical Genomics.


  Baylor Genetics'' developer surface includes pricing, engineering blog, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baylor-genetics/baylor-genetics-2026-10-11T101630.png
security:
- kind: domain-security
  name: Baylor Genetics Domain Security
  slug: baylor-genetics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: baylor-genetics
tags:
- Genetic Testing
- Whole Genome Sequencing
- Precision Diagnostics
- Clinical Genomics
website: https://www.baylorgenetics.com
---
