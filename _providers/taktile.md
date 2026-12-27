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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://engineering.taktile.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.taktile.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.taktile.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taktile.com/
- group: company
  title: ''
  type: Blog
  url: https://www.taktile.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taktile-org
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taktile.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.taktile.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taktile.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.taktile.com/security-governance
- group: auth
  title: ''
  type: Security
  url: https://www.taktile.com/security-governance
- group: design
  href: https://artifacts.apis.io/taktile/conformance/taktile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taktile-conformance.yml
- group: auth
  href: https://artifacts.apis.io/taktile/security/taktile-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taktile-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taktile/security/taktile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taktile-domain-security.yml
- group: design
  href: https://artifacts.apis.io/taktile/lifecycle/taktile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taktile-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/taktile/llms/taktile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taktile-llms.txt
- group: other
  href: https://artifacts.apis.io/taktile/privacy/taktile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taktile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taktile/compliance/taktile-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taktile-compliance.yml
created: '2026-07-17'
description: Taktile is an agentic decision platform for financial institutions that combines AI speed with human oversight to automate and optimize high-stakes decisions across banking and insurance. Its Decision Engine, AI Agent Manager, Case Manager, and Context Layer power onboarding and KYC, credit underwriting, AML and fraud investigation, claims processing, and insurance underwriting. Teams design, test, deploy, and monitor decision flows and AI agents through a no-code studio backed by real-time APIs (the Taktile API and Flow API), with enterprise-grade infrastructure, data integrations, and governance controls.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taktile.png
layout: provider
modified: '2026-10-06'
name: taktile
nav: Providers
network: true
overview: 'taktile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decisioning, Decision Automation, Credit Risk, and Underwriting.


  taktile''s developer surface includes documentation, engineering blog, changelog, and 15 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 16.6
      score: 23.1
      weight: 0.15
    base: 17.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 18.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taktile/taktile-2026-09-02T162439.png
security:
- kind: domain-security
  name: taktile Domain Security
  slug: taktile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: taktile Vulnerability Disclosure
  slug: taktile-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: taktile
tags:
- Company
- Decisioning
- Decision Automation
- Credit Risk
- Underwriting
- Fraud Prevention
- KYC
- Financial Services
- Insurance
- AI Agents
- Machine Learning
website: https://www.taktile.com/
---
