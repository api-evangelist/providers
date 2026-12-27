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
- group: company
  title: ''
  type: Website
  url: https://www.foundationmedicine.com
- group: company
  title: ''
  type: Blog
  url: https://www.foundationmedicine.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.foundationmedicine.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foundationmedicine.com/privacy
- group: auth
  href: https://artifacts.apis.io/foundation-medicine/security/foundation-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundation-medicine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/foundation-medicine/security/foundation-medicine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foundation-medicine-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/roche?view_policy=true
- group: agent
  href: https://artifacts.apis.io/foundation-medicine/well-known/foundation-medicine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foundation-medicine-well-known.yml
- group: auth
  href: https://artifacts.apis.io/foundation-medicine/well-known/foundation-medicine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foundation-medicine-security.txt
- group: agent
  href: https://artifacts.apis.io/foundation-medicine/llms/foundation-medicine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundation-medicine-llms.txt
created: '2026-07-17'
description: Foundation Medicine is a molecular information and precision cancer diagnostics company that develops comprehensive genomic profiling (CGP) tests for solid tumors, blood cancers, and sarcomas, including its FoundationOne family of assays. Its testing analyzes patient tumor and liquid-biopsy samples to identify genomic alterations that can inform targeted therapy, immunotherapy, and clinical-trial matching, and it partners with biopharma on companion diagnostics and clinical-trial enrollment. A Roche company, it has delivered more than 1.5 million patient CGP reports and supports 950+ clinical trials. This profile was surfaced as a venture-portfolio lead (gv, kleiner-perkins) and enriched by the API Evangelist pipeline; the company publishes no public developer API or portal, so this record captures its public web, legal, and security-disclosure surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/foundation-medicine.png
layout: provider
modified: '2026-07-19'
name: Foundation Medicine
nav: Providers
network: true
overview: 'Foundation Medicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Genomics, Cancer Diagnostics, and Precision Medicine.


  Foundation Medicine''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundation-medicine/foundation-medicine-2026-07-25T215035.png
security:
- kind: domain-security
  name: Foundation Medicine Domain Security
  slug: foundation-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foundation Medicine Vulnerability Disclosure
  slug: foundation-medicine-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: foundation-medicine
tags:
- Company
- Life Sciences
- Genomics
- Cancer Diagnostics
- Precision Medicine
- Molecular Profiling
- Healthcare
website: https://www.foundationmedicine.com
---
