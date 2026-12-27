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
  url: https://www.cape.co/
- group: operate
  title: ''
  type: Support
  url: https://support.cape.co
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.cape.co
- group: company
  title: ''
  type: Blog
  url: https://www.cape.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cape.co/blog/rss.xml
- group: start
  title: ''
  type: SignUp
  url: https://www.cape.co/get-cape
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cape.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cape.co/privacy-summary
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cape.co/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cape.co/
- group: auth
  title: ''
  type: Security
  url: https://cape.co/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/cape/security/cape-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cape-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cape/security/cape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cape-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cape/security/cape-trust-center.yml
  title: Cape Trust Center artifact
  type: TrustCenter
  url: security/cape-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cape/well-known/cape-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cape-security.txt
- group: agent
  href: https://artifacts.apis.io/cape/well-known/cape-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cape-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cape/llms/cape-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cape-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cape/terms/cape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cape/privacy/cape-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cape-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cape/compliance/cape-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cape-compliance.yml
- group: other
  href: https://artifacts.apis.io/cape/eligibility/cape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cape-eligibility.yml
created: '2026-07-17'
description: Cape is a privacy-first U.S. mobile carrier (mobile virtual network operator) that leases physical tower capacity from major operators but builds and runs its own mobile core and SIMs, enabling privacy-enhancing controls that traditional carriers cannot offer. Features include daily identifier rotation (changing SIM ID numbers to disrupt persistent tracking), minimal data collection, disappearing call logs, secondary phone numbers, SIM-swap protection, network lock, and secure global roaming. Founded in 2022 by John Doyle and Nicholas Espinoza and headquartered in Arlington, Cape serves privacy-conscious consumers, enterprises, and U.S. government agencies, and has raised roughly $190M from investors including Andreessen Horowitz, Bain Capital Ventures, IVP, and Costanoa Ventures. Cape publishes no public developer API; this profile is an API Evangelist network company record enriched from Cape's public web surface.
image: https://cdn.sanity.io/images/9u514z6s/development/608e15873d6f442b9a990c5839a4d37940cbd047-1600x900.png
layout: provider
modified: '2026-07-18'
name: Cape
nav: Providers
network: true
overview: 'Cape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Mobile, Telecommunications, and Carrier.


  Cape''s developer surface includes support, engineering blog, signup flow, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 20.4
      score: 23.7
      weight: 0.15
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cape/cape-2026-07-25T204359.png
security:
- kind: domain-security
  name: Cape Domain Security
  slug: cape-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cape Vulnerability Disclosure
  slug: cape-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cape Trust Center
  slug: cape-trust-center
  summary_line: SOC 2 Type 1
slug: cape
tags:
- Company
- Privacy
- Mobile
- Telecommunications
- Carrier
- MVNO
- Security
- Consumer
website: https://www.cape.co/
---
