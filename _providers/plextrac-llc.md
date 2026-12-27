---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PlexTrac's JWT-authenticated REST API (v1 and v2) for managing clients, reports, findings, assets, and content-library writeups, along with tenant/RBAC administration and outbound webhooks. The base U
  name: PlexTrac API
  slug: plextrac-api
artifact_total: 8
asyncapis:
- description: ''
  name: Plextrac Llc Webhooks
  slug: plextrac-llc-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/plextrac-llc/plans/plextrac-llc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plextrac-llc-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://plextrac.com/feed/
- group: auth
  href: https://artifacts.apis.io/plextrac-llc/security/plextrac-llc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plextrac-llc-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/9cbbf37d-0c38-11ee-865f-029d78a187d9
- group: auth
  href: https://artifacts.apis.io/plextrac-llc/security/plextrac-llc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plextrac-llc-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://plextrac.com/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/plextrac-llc/security/plextrac-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plextrac-llc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plextrac.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plextrac.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.plextrac.com/
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.plextrac.com/
- group: company
  title: ''
  type: Blog
  url: https://plextrac.com/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://plextrac.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plextrac.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plextrac.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/plextrac-llc/llms/plextrac-llc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plextrac-llc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/plextrac-llc/terms/plextrac-llc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plextrac-llc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plextrac-llc/privacy/plextrac-llc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plextrac-llc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plextrac-llc/eligibility/plextrac-llc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plextrac-llc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plextrac-llc/ai-preferences/plextrac-llc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plextrac-llc-ai-preferences.yml
created: '2026-07-17'
description: PlexTrac is a penetration test reporting and proactive exposure management platform that unifies offensive security data from pentests, vulnerability scanners, and bug bounty programs into a single system of record. It automates pentest report authoring (including AI-assisted findings), centralizes and prioritizes vulnerability data by business impact, and drives remediation through workflows integrated with tools such as Jira and ServiceNow. PlexTrac exposes a JWT-authenticated REST API (v1 and v2) for managing clients, reports, findings, assets, and content-library writeups, plus RBAC/tenant administration and outbound webhooks, letting security teams and MSSPs integrate reporting and remediation into their own pipelines.
finops:
- has_sources: true
  method: derived
  name: PlexTrac Finops
  primary_unit: ''
  service_category: ''
  slug: plextrac-llc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plextrac-llc.png
layout: provider
modified: '2026-10-06'
name: PlexTrac
nav: Providers
network: true
overview: 'PlexTrac is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Penetration Testing, Vulnerability Management, and Security Reporting.


  The PlexTrac catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  PlexTrac''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: PlexTrac Plans Pricing
  plan_count: 3
  slug: plextrac-llc-plans-pricing
random_paper: 27
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 44.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 47.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plextrac-llc/plextrac-llc-2026-09-02T151518.png
security:
- kind: authentication
  name: PlexTrac Authentication
  slug: plextrac-llc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PlexTrac Domain Security
  slug: plextrac-llc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PlexTrac Vulnerability Disclosure
  slug: plextrac-llc-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: PlexTrac Trust Center
  slug: plextrac-llc-trust-center
  summary_line: SOC 2, ISO 27001
slug: plextrac-llc
tags:
- Company
- Cybersecurity
- Penetration Testing
- Vulnerability Management
- Security Reporting
- Exposure Management
- Offensive Security
- MSSP
- Remediation
website: https://plextrac.com/
---
