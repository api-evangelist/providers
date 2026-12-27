---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.saama.com/about/company/security-compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saamaresearch
- group: operate
  href: https://artifacts.apis.io/saama/rate-limits/saama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saama/plans/saama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saama-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/saama/llms/saama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saama-llms.txt
- group: build
  href: https://artifacts.apis.io/saama/packages/saama-packages.yml
  title: ''
  type: Packages
  url: packages/saama-packages.yml
- group: design
  href: https://artifacts.apis.io/saama/conformance/saama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saama-conformance.yml
- group: auth
  href: https://artifacts.apis.io/saama/security/saama-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saama-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/saama/security/saama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saama.com/
- group: company
  title: ''
  type: Blog
  url: https://www.saama.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.saama.com/feed/
- group: company
  title: ''
  type: Newsroom
  url: https://www.saama.com/news/
- group: operate
  title: ''
  type: Support
  url: https://support.saama.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saama.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saama.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saama-technologies
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/saama_stock/
- group: commercial
  href: https://artifacts.apis.io/saama/terms/saama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saama-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saama/privacy/saama-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saama-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saama/compliance/saama-compliance.yml
  title: ''
  type: Attestations
  url: compliance/saama-compliance.yml
- group: other
  href: https://artifacts.apis.io/saama/eligibility/saama-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saama-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/saama/data-license/saama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saama-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Saama serves no developer host at all - developer.saama.com, docs.saama.com, api.saama.com, apidocs.saama.com, mcp.saama.com and status.saama.com are every one of them DNS NXDOMAIN - and on the marketing site /api/, /developers/ and /docs/ all HTTP 301 straight back to the homepage, so the API its own Smart Medical Coding page advertises ("inbound/outbound APIs, EDC connectors, and token-based authentication") is documented only behind support.saama.com, which 302s to a Freshdesk customer login.
  evidence:
  - status: 301
    url: https://www.saama.com/api/
  - status: 301
    url: https://www.saama.com/developers/
  - status: 301
    url: https://www.saama.com/docs/
  - status: <no response>
    url: https://developer.saama.com/
  - status: <no response>
    url: https://api.saama.com/
  - status: 302
    url: https://support.saama.com/
  - status: 404
    url: https://www.saama.com/llms.txt
  - status: 404
    url: https://www.saama.com/.well-known/security.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Saama (Saama Technologies, Inc.) is a Campbell, California life-sciences technology company that builds AI-powered clinical analytics software for biopharmaceutical sponsors and CROs. Its platform ingests, curates and animates clinical trial data through products including the Data Hub, Smart Data Quality (SDQ), Operational Insights, Patient Insights, Source to Submission (S2S) and the BRAIN family (BRAIN SDTM, BRAIN SCE, BRAIN Visualization, BRAIN Consortium), alongside a set of modular Clinical AI Agents announced in 2025. Saama states its platform offers 40-plus pre-built connectors and that its agents are "connected via APIs", but as of this profile the company publishes no public developer portal, API reference or machine-readable specification - technical documentation and the support portal both sit behind a customer login.
image: https://www.saama.com/wp-content/uploads/hero.png
layout: provider
modified: '2026-08-26'
name: Saama
nav: Providers
network: true
overview: 'Saama is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Life Sciences, Clinical Trials, Clinical Data Management, Analytics, and Artificial Intelligence.


  Saama''s developer surface includes engineering blog, support, and 21 more developer resources.'
plans:
- name: Saama Plans Pricing
  plan_count: 0
  slug: saama-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Saama Rate Limits
  slug: saama-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saama/saama-2026-09-02T154233.png
security:
- kind: authentication
  name: Saama Authentication
  slug: saama-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Saama Domain Security
  slug: saama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Saama Trust Center
  slug: saama-trust-center
  summary_line: ISO/IEC 27001:2013, 21 CFR Part 11, ICH E6 (Good Clinical Practice), FIPS 140-2
slug: saama
tags:
- Life Sciences
- Clinical Trials
- Clinical Data Management
- Analytics
- Artificial Intelligence
- Machine Learning
- Pharmaceuticals
- Healthcare
- Data Platform
- CDISC
website: https://www.saama.com/
---
