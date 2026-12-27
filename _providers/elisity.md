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
  url: https://www.elisity.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/elisity/security/elisity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elisity-domain-security.yml
- group: design
  href: https://artifacts.apis.io/elisity/conformance/elisity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elisity-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.elisity.com/company#soc-2-compliance
- group: company
  title: ''
  type: Website
  url: https://www.elisity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.elisity.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://support.elisity.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.elisity.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elisity.com/customer-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elisity.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/elisity/terms/elisity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elisity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elisity/privacy/elisity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elisity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elisity/compliance/elisity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elisity-compliance.yml
- group: other
  href: https://artifacts.apis.io/elisity/eligibility/elisity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elisity-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/elisity/data-license/elisity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elisity-data-license.yml
created: '2026-07-17'
description: Elisity is a San Jose-based cybersecurity company (founded 2019, backed by Insight Partners) that builds an AI-powered, identity-based microsegmentation platform for Zero Trust security. Elisity discovers, classifies, and continuously monitors every user, workload, and device, then enforces dynamic least-privilege policies to stop lateral movement, without agents, new hardware, or network changes, by leveraging the Cisco, Arista, and Juniper switches organizations already own. The platform centers on Elisity IdentityGraph (real-time asset visibility enriched from sources like Active Directory, CrowdStrike, and Armis), a Dynamic Policy Engine, lightweight Virtual Edge container software that syncs policy to existing infrastructure, and the Cloud Control Center admin portal. Its product API and Open Connector integration API are documented inside the authenticated Cloud Control Center rather than a public developer portal. Elisity is used by Fortune 500 healthcare systems, manufacturers,
  and pharmaceutical firms for IoMT, OT/ICS, and enterprise segmentation.
image: https://www.elisity.com/hubfs/elisity-logo-square-2024-glyph-1.png
layout: provider
modified: '2026-10-06'
name: Elisity
nav: Providers
network: true
overview: 'Elisity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Microsegmentation, Zero Trust, and Network Security.


  Elisity''s developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 19.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elisity/elisity-2026-07-25T213140.png
security:
- kind: domain-security
  name: Elisity Domain Security
  slug: elisity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elisity
tags:
- Company
- Cybersecurity
- Microsegmentation
- Zero Trust
- Network Security
- Identity
- OT Security
- Healthcare Security
website: https://www.elisity.com/
---
