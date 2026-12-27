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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://mimic.com
- group: company
  title: ''
  type: Blog
  url: https://mimic.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.mimic.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mimic.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mimic.com/privacy-notice
- group: auth
  href: https://artifacts.apis.io/mimic/security/mimic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mimic/security/mimic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mimic-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://mimic.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/mimic/security/mimic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mimic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mimic.com/technical-and-organizational-measures
- group: commercial
  href: https://artifacts.apis.io/mimic/terms/mimic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mimic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mimic/privacy/mimic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mimic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mimic/compliance/mimic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mimic-compliance.yml
- group: other
  href: https://artifacts.apis.io/mimic/eligibility/mimic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mimic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mimic/data-license/mimic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mimic-data-license.yml
created: '2026-07-17'
description: Mimic is an enterprise cybersecurity company building ransomware and AI-threat defense based on "Known-Good Enforcement" at the kernel level. Its SaaS platform models a system's authorized state and blocks unauthorized modifications, detecting ransomware in fractions of a second to deflect attacks before they can encrypt data or damage infrastructure, and providing rapid-recovery technology that restores in seconds-to-minutes rather than days. Product lines include Ransomware Defense, AI Shield (Guard/Patch/Trace) and Agentic AI Governance. Founded in 2023 and headquartered in Palo Alto, California, Mimic raised a $27M seed and a $50M Series A led by GV (Google Ventures) and Menlo Ventures, with Ballistic Ventures, Team8, Wing Venture Capital and Shield Capital participating; former Mandiant CEO Kevin Mandia joined its board. The platform is enterprise/government-facing (sold via demo, no public developer API) and is aligned with GDPR, SOC 1 & 2, IL4/IL5 and holds FedRAMP Ready
  status. Added to the API Evangelist network as a VC-portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mimic.png
layout: provider
modified: '2026-07-20'
name: Mimic
nav: Providers
network: true
overview: 'Mimic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Cybersecurity, Ransomware Defense, and Endpoint Security.


  Mimic''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mimic/mimic-2026-08-07T172921.png
security:
- kind: domain-security
  name: Mimic Domain Security
  slug: mimic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mimic Vulnerability Disclosure
  slug: mimic-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Mimic Trust Center
  slug: mimic-trust-center
  summary_line: FedRAMP Ready, SOC 1, SOC 2, GDPR, IL4, IL5
slug: mimic
tags:
- Company
- Enterprise
- Cybersecurity
- Ransomware Defense
- Endpoint Security
- Threat Detection
- AI Security
- Software-as-a-Service
website: https://mimic.com
---
