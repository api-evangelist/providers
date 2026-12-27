---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/nucleus-genomics/rate-limits/nucleus-genomics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nucleus-genomics-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/nucleus-genomics/security/nucleus-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nucleus-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mynucleus.com
- group: company
  title: ''
  type: Blog
  url: https://mynucleus.com/blog
- group: operate
  title: ''
  type: Support
  url: https://mynucleus.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://mynucleus.com/products
- group: start
  title: ''
  type: SignUp
  url: https://app.mynucleus.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mynucleus.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mynucleus.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nucleus-Genomics
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mynucleus.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mynucleus.com
- group: auth
  title: ''
  type: Security
  url: https://app.mynucleus.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/nucleus-genomics/well-known/nucleus-genomics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nucleus-genomics-security.txt
- group: agent
  href: https://artifacts.apis.io/nucleus-genomics/well-known/nucleus-genomics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nucleus-genomics-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nucleus-genomics/llms/nucleus-genomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nucleus-genomics-llms.txt
- group: auth
  href: https://artifacts.apis.io/nucleus-genomics/conformance/nucleus-genomics-conformance.yml
  title: ''
  type: Compliance
  url: conformance/nucleus-genomics-conformance.yml
- group: design
  href: https://artifacts.apis.io/nucleus-genomics/conformance/nucleus-genomics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nucleus-genomics-conformance.yml
- group: design
  href: https://artifacts.apis.io/nucleus-genomics/lifecycle/nucleus-genomics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nucleus-genomics-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/nucleus-genomics/plans/nucleus-genomics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nucleus-genomics-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/nucleus-genomics/security/nucleus-genomics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nucleus-genomics-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/nucleus-genomics/terms/nucleus-genomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nucleus-genomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nucleus-genomics/privacy/nucleus-genomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nucleus-genomics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nucleus-genomics/compliance/nucleus-genomics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nucleus-genomics-compliance.yml
- group: other
  href: https://artifacts.apis.io/nucleus-genomics/eligibility/nucleus-genomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nucleus-genomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nucleus-genomics/ai-preferences/nucleus-genomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nucleus-genomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nucleus-genomics/data-license/nucleus-genomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nucleus-genomics-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Nucleus sells a direct-to-consumer DNA test and an IVF service and ships no developer surface at all - /developers, /api and /docs all 404 on mynucleus.com, the member app at app.mynucleus.com is a static Next.js export whose JavaScript bundle contains no API host, the GitHub org Nucleus-Genomics has zero public repositories, and the company's own llms.txt describes products and pricing without naming a single endpoint.
  evidence:
  - status: 404
    url: https://mynucleus.com/developers
  - status: 404
    url: https://mynucleus.com/openapi.json
  - status: 404
    url: https://app.mynucleus.com/openapi.json
  - status: 404
    url: https://app.mynucleus.com/graphql
  - status: 200
    url: https://api.github.com/orgs/Nucleus-Genomics/repos
  - status: 200
    url: https://mynucleus.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Nucleus Genomics (product brand "Nucleus", mynucleus.com) is a New York based consumer genomics company founded in 2021 by Kian Sadeghi. It sells a physician-ordered, clinical-grade DNA health test built on 30x whole-genome sequencing (Illumina NovaSeq X) across three products: Health (risk and trait insights across 900+ diseases), Family (preconception carrier screening across 2,000+ inheritable conditions) and IVF+ / Nucleus Embryo (genetics-forward IVF including polygenic embryo screening). Members access results through app.mynucleus.com and can download raw data as VCF or FASTQ. Sequencing is performed in the United States; the company states it is HIPAA compliant, CLIA certified and CAP accredited, and publishes a Vanta-hosted trust center. As of this profiling pass Nucleus publishes no public developer API, API reference, SDK or machine-readable contract — its published machine surface is an llms.txt, a security.txt, an Instatus status page and the trust center.'
image: https://framerusercontent.com/images/2PecGEIaH999a7wI1eyPKXhzb4.jpg
layout: provider
modified: '2026-08-26'
name: Nucleus Genomics
nav: Providers
network: true
overview: 'Nucleus Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Health, Consumer Genetics, and Whole Genome Sequencing.


  Nucleus Genomics'' developer surface includes engineering blog, support, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Nucleus Genomics Plans Pricing
  plan_count: 3
  slug: nucleus-genomics-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Nucleus Genomics Rate Limits
  slug: nucleus-genomics-rate-limits
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 30.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.66
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 31.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nucleus-genomics/nucleus-genomics-2026-09-02T150813.png
security:
- kind: domain-security
  name: Nucleus Genomics Domain Security
  slug: nucleus-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nucleus Genomics Vulnerability Disclosure
  slug: nucleus-genomics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nucleus Genomics Trust Center
  slug: nucleus-genomics-trust-center
  summary_line: HIPAA, CLIA, CAP
slug: nucleus-genomics
tags:
- Company
- Genomics
- Health
- Consumer Genetics
- Whole Genome Sequencing
- Fertility
- IVF
- Carrier Screening
- Precision Medicine
- Biotechnology
website: https://mynucleus.com
---
