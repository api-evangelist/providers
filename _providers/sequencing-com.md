---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 9.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for third-party apps sold in the Sequencing.com Partner Marketplace. Sequencing calls the partner's authentication, job submission and job results endpoints; the partner calls Sequencing's job sta
  name: Sequencing.com Partner Marketplace (App Market) API
  slug: partner-marketplace-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/sequencing-com/plans/sequencing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sequencing-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sequencing-com/conventions/sequencing-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sequencing-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/sequencing-com/sandbox/sequencing-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sequencing-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://sequencing.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/sequencing-com/authentication/sequencing-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sequencing-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sequencing-com/lifecycle/sequencing-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sequencing-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sequencing-com/errors/sequencing-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sequencing-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sequencing-com/conformance/sequencing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sequencing-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sequencing-com/well-known/sequencing-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sequencing-com-security.txt
- group: auth
  href: https://artifacts.apis.io/sequencing-com/well-known/sequencing-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sequencing-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/sequencing-com/well-known/sequencing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sequencing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sequencing-com/hosts/sequencing-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sequencing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sequencing-com/vendors/sequencing-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sequencing-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sequencing.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sequencing.com/contact/developers
- group: docs
  title: ''
  type: Documentation
  url: https://sequencing.com/developer-documentation/api-guides/app-market-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SequencingDOTcom
- group: company
  title: ''
  type: Blog
  url: https://sequencing.com/blog
- group: operate
  title: ''
  type: Support
  url: https://sequencing.com/support
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://sequencing.com/knowledge-center
- group: company
  title: ''
  type: About
  url: https://sequencing.com/about
- group: start
  title: ''
  type: SignUp
  url: https://sequencing.com/sign-up/new-account
- group: start
  title: ''
  type: Login
  url: https://sequencing.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sequencing.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sequencing.com/policies/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sequencingcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sequencing-com/
- group: auth
  href: https://artifacts.apis.io/sequencing-com/security/sequencing-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sequencing-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sequencing-com/security/sequencing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequencing-com-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: The Partner Marketplace (App Market) API is documented only as prose tables on sequencing.com/developer-documentation/api-guides/app-market-api (api.sequencing.com/v1/TpUpdateExternalJob, data.sequencing.com/File/Download); no OpenAPI, AsyncAPI or other contract is published there, on the documented hosts, or in the SequencingDOTcom/App-Market-API GitHub repo (Python sample code only).
  evidence:
  - status: 200
    url: https://sequencing.com/developer-documentation/api-guides/app-market-api
  - status: 403
    url: https://api.sequencing.com/openapi.json
  - status: 404
    url: https://data.sequencing.com/openapi.json
  - status: 200
    url: https://github.com/SequencingDOTcom/App-Market-API
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sequencing.com (Sequencing Inc.) is a consumer and clinical genomics company offering whole genome sequencing (WGS) DNA test kits, free unlimited storage of DNA data, DNA analysis reports and apps, and its Privacy Forever data protection. For developers it runs a partner marketplace with an App Market API, documentation for bioinformatics experts and app developers, a monetization dashboard, and Python bootstrap libraries on GitHub.
image: https://sequencing.com/sites/default/files/wysiwyg/14/sequencing.png
layout: provider
modified: '2026-12-24'
name: Sequencing.com
nav: Providers
network: true
overview: 'Sequencing.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, DNA Sequencing, Whole Genome Sequencing, and Health.


  Sequencing.com''s developer surface includes sandbox, authentication, documentation, engineering blog, support, signup flow, and 23 more developer resources.'
plans:
- name: Sequencing.com Plans Pricing
  plan_count: 1
  slug: sequencing-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Sequencing.com Rate Limits
  slug: sequencing-com-rate-limits
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 12.1
      score: 27.6
      weight: 0.15
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sequencing.com Authentication
  slug: sequencing-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sequencing.com Domain Security
  slug: sequencing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sequencing.com Vulnerability Disclosure
  slug: sequencing-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sequencing-com
tags:
- Company
- Genomics
- DNA Sequencing
- Whole Genome Sequencing
- Health
- Bioinformatics
- Marketplace
website: https://sequencing.com
---
