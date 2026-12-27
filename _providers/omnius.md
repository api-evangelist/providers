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
  href: https://artifacts.apis.io/omnius/security/omnius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omnius.com
- group: company
  title: ''
  type: Blog
  url: https://omnius.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://omnius.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omnius.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omnius.com/legal/tos/
- group: commercial
  href: https://artifacts.apis.io/omnius/terms/omnius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omnius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omnius/privacy/omnius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omnius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omnius/eligibility/omnius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omnius-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/omnius/data-license/omnius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omnius-data-license.yml
created: '2026-07-17'
description: omni:us (operated by Qidenus Group GmbH, Berlin) is an insurance technology company building agentic AI for claims processing. Its platform automates end-to-end claims handling — from first notice of loss to settlement — across property, casualty, and marine lines, combining document intake, machine reading of structured and unstructured text, images and handwriting, and decision support trained on millions of annotated claims and insurance documents. Products include No-Touch Claim Automation, an Agentic Co-Pilot for complex claim decisions, Leakage Reduction, and a custom Insurance AI Modeller. omni:us was surfaced as a portfolio company of the venture firm Anthemis and added to the API Evangelist network. As of this enrichment pass the company markets an enterprise B2B product sold direct to carriers; it publishes a public marketing site, blog, and legal terms, but exposes no public developer portal, API documentation, or machine-readable API contract.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omnius.png
layout: provider
modified: '2026-07-20'
name: Omnius
nav: Providers
network: true
overview: 'Omnius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Claims Automation, and Artificial Intelligence.


  Omnius'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 16.6
      score: 10.0
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnius/omnius-2026-08-07T190201.png
security:
- kind: domain-security
  name: Omnius Domain Security
  slug: omnius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: omnius
tags:
- Company
- Insurance
- Insurtech
- Claims Automation
- Artificial Intelligence
- AI Agents
- Document Processing
- Machine Learning
website: https://omnius.com
---
