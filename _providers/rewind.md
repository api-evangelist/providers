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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://rewind.com/feed/
- group: company
  title: ''
  type: Website
  url: https://rewind.com/
- group: operate
  title: ''
  type: Support
  url: https://help.rewind.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://rewind.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rewind.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.rewind.com/users/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rewind.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rewind.com/legal/privacy-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rewindio
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rewind.com/
- group: design
  href: https://artifacts.apis.io/rewind/lifecycle/rewind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rewind-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/rewind/security/rewind-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rewind-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rewind.com/trust/
- group: auth
  href: https://artifacts.apis.io/rewind/security/rewind-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rewind-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://rewind.com/legal/vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/rewind/well-known/rewind-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rewind-security.txt
- group: agent
  href: https://artifacts.apis.io/rewind/well-known/rewind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rewind-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rewind/security/rewind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rewind-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rewind/terms/rewind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rewind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rewind/privacy/rewind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rewind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rewind/compliance/rewind-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rewind-compliance.yml
- group: other
  href: https://artifacts.apis.io/rewind/eligibility/rewind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rewind-eligibility.yml
created: '2026-07-17'
description: Rewind is an Ottawa-based SaaS data backup and recovery company that provides automated, item-level backups and rapid self-serve restoration for more than 20 cloud applications across ecommerce, development, accounting, productivity, and IT/security categories, including Shopify, BigCommerce, Klaviyo, Mailchimp, GitHub, Jira, Confluence, Bitbucket, Azure DevOps, Miro, QuickBooks Online, monday.com, Trello, Okta, and MS Entra ID. Trusted by 25,000+ organizations protecting over 7 petabytes of data, Rewind is SOC 2 Type II, ISO 27001, HIPAA, GDPR, and CCPA aligned. Rewind is backed by Bessemer Venture Partners and Insight Partners. Rewind delivers its protection as a hosted SaaS product and does not publish a public developer API; this profile captures its security posture and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rewind.png
layout: provider
modified: '2026-10-06'
name: Rewind
nav: Providers
network: true
overview: 'Rewind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Backup, Data Recovery, and Software-as-a-Service.


  Rewind''s developer surface includes support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 23.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rewind/rewind-2026-09-02T153736.png
security:
- kind: domain-security
  name: Rewind Domain Security
  slug: rewind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rewind Vulnerability Disclosure
  slug: rewind-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rewind Trust Center
  slug: rewind-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR, CCPA, DORA
slug: rewind
tags:
- Company
- Cloud
- Backup
- Data Recovery
- Software-as-a-Service
- Data Protection
- Disaster Recovery
- Security
website: https://rewind.com/
---
