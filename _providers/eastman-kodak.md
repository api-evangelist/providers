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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/eastman-kodak/security/eastman-kodak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eastman-kodak-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eastman-kodak/well-known/eastman-kodak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eastman-kodak-well-known.yml
- group: operate
  href: https://artifacts.apis.io/eastman-kodak/changelog/eastman-kodak-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eastman-kodak-changelog.yml
- group: design
  href: https://artifacts.apis.io/eastman-kodak/conformance/eastman-kodak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eastman-kodak-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/eastman-kodak/plans/eastman-kodak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eastman-kodak-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eastman-kodak/rate-limits/eastman-kodak-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eastman-kodak-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/eastman-kodak/packages/eastman-kodak-packages.yml
  title: ''
  type: Packages
  url: packages/eastman-kodak-packages.yml
- group: agent
  href: https://artifacts.apis.io/eastman-kodak/llms/eastman-kodak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eastman-kodak-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://workflowhelp.kodak.com/display/DOC/Workflow+Documentation
- group: operate
  title: ''
  type: Support
  url: https://www.kodak.com/en/print/page/support/
- group: company
  title: ''
  type: Blog
  url: https://www.kodak.com/en/company/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodak.com/en/company/page/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kodak.com/en/company/page/site-terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eastman-kodak
- group: company
  title: ''
  type: Website
  url: https://www.kodak.com/en/
- group: company
  title: ''
  type: About
  url: https://www.kodak.com/en/company/home/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.kodak.com/en/company/press-releases/
- group: operate
  title: ''
  type: Contact
  url: https://www.kodak.com/en/company/page/contact-us/
- group: commercial
  href: https://artifacts.apis.io/eastman-kodak/terms/eastman-kodak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eastman-kodak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eastman-kodak/privacy/eastman-kodak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eastman-kodak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eastman-kodak/eligibility/eastman-kodak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eastman-kodak-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eastman-kodak/data-license/eastman-kodak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eastman-kodak-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: Kodak ships real software (PRINERGY Workflow, PRINERGY On Demand, ColorFlow, InSite) and even names four of its own cloud APIs in public documentation, but only as firewall allow-list entries on obfuscated Azure hosts that answer 403 to the public, and no developer portal, API reference, SDK or machine-readable contract exists anywhere on kodak.com.
  evidence:
  - status: 0
    url: https://developer.kodak.com/
  - status: 0
    url: https://api.kodak.com/
  - status: 404
    url: https://www.kodak.com/llms.txt
  - status: 403
    url: https://agentncw6dbzhv4klo.azurewebsites.net/
  - status: 200
    url: https://workflowhelp.kodak.com/display/POD/Prinergy+Cloud+Connectivity
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: Eastman Kodak Company is a global commercial printing and imaging company that provides hardware, software, consumables, and services to customers in the print, packaging, publishing, manufacturing, and entertainment industries. Kodak does not currently publish a public developer program or API portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eastman-kodak.png
layout: provider
modified: '2026-09-06'
name: Eastman Kodak
nav: Providers
network: true
overview: 'Eastman Kodak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, Imaging, Packaging, Manufacturing, and Print Workflow.


  Eastman Kodak''s developer surface includes changelog, documentation, support, engineering blog, and 18 more developer resources.'
plans:
- name: Eastman Kodak Plans Pricing
  plan_count: 0
  slug: eastman-kodak-plans-pricing
press:
- date: ''
  title: Press Releases
  url: https://www.kodak.com/en/company/press-releases/
- date: ''
  title: Kodak posts Q1 2026 revenue of $265 million | KODK 8-K ...
  url: https://www.stocktitan.net/sec-filings/KODK/8-k-eastman-kodak-co-reports-material-event-b02bd4b6ee83.html
- date: ''
  title: Kodak Reports Fourth-Quarter and Full-Year 2025 ...
  url: https://www.businesswire.com/news/home/20260312377142/en/Kodak-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results
- date: ''
  title: Kodak Reports Second-Quarter 2025 Financial Results
  url: https://www.kodak.com/en/company/press-release/q2-2025-financial-results/
- date: ''
  title: Kodak press-release
  url: https://www.silverfast.com/show/kodak-press-release/de.html
random_paper: 32
rate_limits:
- limit_count: 0
  name: Eastman Kodak Rate Limits
  slug: eastman-kodak-rate-limits
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 19.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eastman-kodak/eastman-kodak-2026-06-20T180400.png
security:
- kind: domain-security
  name: Eastman Kodak Domain Security
  slug: eastman-kodak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eastman-kodak
tags:
- Printing
- Imaging
- Packaging
- Manufacturing
- Print Workflow
- Photography
- Advanced Materials
website: https://www.kodak.com/en/
---
