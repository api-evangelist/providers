---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 10
common:
- group: company
  title: AIG Aviation & Aerospace Insurance
  type: Website
  url: https://www.aig.com/home/risk-solutions/business/specialty-risks/aviation
- group: docs
  title: Airline Insurance
  type: Documentation
  url: https://www.aig.com/home/risk-solutions/business/specialty-risks/aerospace-and-aviation/airline
- group: docs
  title: Unmanned Aircraft Systems Insurance
  type: Documentation
  url: https://www.aig.com/home/risk-solutions/business/specialty-risks/aerospace-and-aviation/unmanned-aircraft-systems
- group: docs
  title: AIG Aviation (UK)
  type: Documentation
  url: https://www.aig.co.uk/home/risk-solutions/business/aviation
- group: operate
  title: Report an Aerospace Claim
  type: Support
  url: https://www.aig.com/home/claims/report-a-claim/specialty-aerospace
- group: start
  title: AIG Claims Portal
  type: Portal
  url: https://www-249.aig.com/
- group: start
  title: myAIG Broker Portal
  type: Portal
  url: https://www.myaig.com
- group: operate
  title: AIG Contact
  type: Support
  url: https://www.aig.com/home/contact
- group: docs
  title: AIG Aerospace Highlight Sheet
  type: Documentation
  url: https://www.aig.com/content/dam/aig/america-canada/us/documents/business/highlight-sheet/aig-aerospace-highlight-sheet.pdf
- group: company
  title: AIG Newsroom
  type: Blog
  url: https://www.aig.com/home/newsroom/stories
- group: company
  title: AIG on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/aig
- group: auth
  title: AIG Vulnerability Disclosure Program
  type: Security
  url: https://www.aig.com/home/about/cyber-and-information-security/vulnerability-disclosure
- group: commercial
  title: AIG Privacy Policy
  type: PrivacyPolicy
  url: https://www.aig.com/privacy-policy
- group: commercial
  title: AIG Terms of Use
  type: TermsOfService
  url: https://www.aig.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/aig-aerospace/security/aig-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aig-aerospace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aig-aerospace/security/aig-aerospace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aig-aerospace-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/aig-aerospace/llms/aig-aerospace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aig-aerospace-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aig-aerospace/plans/aig-aerospace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aig-aerospace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aig-aerospace/rate-limits/aig-aerospace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aig-aerospace-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/aig-aerospace/packages/aig-aerospace-packages.yml
  title: ''
  type: Packages
  url: packages/aig-aerospace-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aig-aerospace/terms/aig-aerospace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aig-aerospace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aig-aerospace/privacy/aig-aerospace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aig-aerospace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aig-aerospace/eligibility/aig-aerospace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aig-aerospace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aig-aerospace/ai-preferences/aig-aerospace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aig-aerospace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aig-aerospace/data-license/aig-aerospace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aig-aerospace-data-license.yml
coverage:
  checked: '2026-09-14'
  detail: AIG Aerospace is a specialty-insurance line inside American International Group, not a software business — its whole public surface is the aviation pages on aig.com plus ten PDF application forms, quoting and binding happen through appointed brokers, and no AIG host served an OpenAPI, a /.well-known/ document or any developer portal when probed (AIG's own former portal host www.developers.aig.com refuses TCP connections on 443).
  evidence:
  - status: 200
    url: https://www.aig.com/home/risk-solutions/business/specialty-risks/aviation
  - status: 404
    url: https://www.aig.com/openapi.json
  - status: 0
    url: https://www.developers.aig.com/apis
  - status: 403
    url: https://www.aig.com/.well-known/api-catalog
  - status: 404
    url: https://developer.aig.com/
  reason: no-developer-program
  state: none
created: '2026-09-14'
description: 'AIG Aerospace is the aviation and aerospace specialty insurance business of American International Group, Inc. (AIG), underwriting hull and liability cover for airlines, general aviation owners and operators, aircraft and component manufacturers, MRO and distribution businesses, airports, ground handlers and service providers, and unmanned aircraft systems, backed by dedicated aerospace claims adjusters and aviation attorneys on a 24/7 hotline. It is a line of business rather than a software company: it publishes no developer portal, no OpenAPI or other machine-readable contract, no SDK, no webhooks and no self-service signup. Its public surface is marketing pages on aig.com plus PDF application forms; quoting and binding run through appointed brokers and claims through authenticated AIG portals. AIG''s one API gateway, commercial.api.aig.com, is contract-only, serves the parent''s broker applications rather than aerospace, and is profiled at api-evangelist/aig.'
features:
- description: Up to 15% of a $2.5B limit of liability on airline risks in a leading or following position, for operators from small scheduled charter to international wide-body.
  name: Airline Hull & Liability
- description: Hull and liability for owners, operators and aircraft management companies, up to $100M agreed hull value and $650M liability limits.
  name: General Aviation
- description: Aerospace product liability for manufacturers, distributors, and maintenance, repair and overhaul operations.
  name: Aviation Product Liability
- description: Liability cover for airport operators, fixed-base operators, ground handlers and aviation service providers.
  name: Airports, Ground Handlers & Service Providers
- description: Physical damage and third-party liability written for drone and UAS exposures, with a dedicated application form.
  name: Unmanned Aircraft Systems
- description: Dedicated aerospace adjusters and aviation attorneys on a 24/7 hotline, with the AIG Claims Promise advancing 50% of AIG's share within 7 days of confirmed coverage and ownership.
  name: Aerospace Claims
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aig.png
layout: provider
modified: '2026-09-14'
name: AIG Aerospace
nav: Providers
network: true
overview: 'AIG Aerospace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Aviation, Aerospace, Specialty Insurance, and Property and Casualty.


  AIG Aerospace''s developer surface includes documentation, support, developer portal, engineering blog, and 21 more developer resources.'
plans:
- name: AIG Aerospace Plans Pricing
  plan_count: 0
  slug: aig-aerospace-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: AIG Aerospace Rate Limits
  slug: aig-aerospace-rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 17.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 18.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aig-aerospace/aig-aerospace-2026-10-11T093258.png
security:
- kind: domain-security
  name: AIG Aerospace Domain Security
  slug: aig-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AIG Aerospace Vulnerability Disclosure
  slug: aig-aerospace-vulnerability-disclosure
  summary_line: Hackerone
slug: aig-aerospace
tags:
- Insurance
- Aviation
- Aerospace
- Specialty Insurance
- Property and Casualty
- Claims
- Unmanned Aircraft
- Enterprise
website: https://www.aig.com/home/risk-solutions/business/specialty-risks/aviation
---
