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
  url: https://pipe.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pipe.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pipe.com
- group: operate
  title: ''
  type: Support
  url: https://pipe.com/help
- group: start
  title: ''
  type: Login
  url: https://app.pipe.com/
- group: company
  title: ''
  type: Blog
  url: https://pipe.com/resources/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipe.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipe.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipe-technologies
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.pipe.com
- group: auth
  title: ''
  type: Security
  url: https://pipe.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/pipe/components/pipe-components.yml
  title: ''
  type: Components
  url: components/pipe-components.yml
- group: agent
  href: https://artifacts.apis.io/pipe/llms/pipe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipe-llms.txt
- group: auth
  href: https://artifacts.apis.io/pipe/security/pipe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pipe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipe/security/pipe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipe-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pipe/terms/pipe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pipe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pipe/privacy/pipe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pipe/compliance/pipe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pipe-compliance.yml
- group: other
  href: https://artifacts.apis.io/pipe/eligibility/pipe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pipe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pipe/ai-preferences/pipe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pipe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pipe/data-license/pipe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipe-data-license.yml
created: '2026-07-17'
description: Pipe is an embedded financial OS that lets platforms — vertical SaaS, payment facilitators, and marketplaces — offer capital and cash-flow tools to the small and medium-sized businesses on their platform without those businesses ever leaving it. Its marquee product, Capital, delivers pre-approved funding offers priced from a business's transaction data, with repayment tied to sales performance rather than fixed monthly payments. Partners integrate via prebuilt embedded UI components, a zero-code Pipe-hosted flow, or a customizable REST API, while Pipe handles the banking partnerships and compliance. Backed by Anthemis and Creandum. This profile was enriched by the API Evangelist pipeline from Pipe's public pages; the full API reference lives behind password-gated partner docs at docs.pipe.com.
image: https://logo.clearbit.com/pipe.com
layout: provider
modified: '2026-07-20'
name: Pipe
nav: Providers
network: true
overview: 'Pipe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Embedded Finance, Capital, and Lending.


  Pipe''s developer surface includes documentation, support, engineering blog, and 18 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 19.5
      score: 25.3
      weight: 0.15
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 24.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pipe/pipe-2026-09-02T151321.png
security:
- kind: domain-security
  name: Pipe Domain Security
  slug: pipe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pipe Vulnerability Disclosure
  slug: pipe-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Pipe Trust Center
  slug: pipe-trust-center
  summary_line: trust center published
slug: pipe
tags:
- Company
- Fintech
- Embedded Finance
- Capital
- Lending
- Payments
- Cash Flow
- Small Business
- Embedded Financial Services
website: https://pipe.com/
---
