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
- group: auth
  title: ''
  type: Compliance
  url: https://www.rangerx.ai/security
- group: agent
  href: https://artifacts.apis.io/ranger-ai/llms/ranger-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ranger-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ranger-ai/hosts/ranger-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ranger-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ranger-ai/vendors/ranger-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ranger-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rangerx.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.rangerx.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rangerx.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.rangerx.ai/blog
- group: auth
  href: https://artifacts.apis.io/ranger-ai/security/ranger-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ranger-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ranger-ai/security/ranger-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ranger-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ranger-ai/security/ranger-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranger-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rangerx.ai
- group: commercial
  href: https://artifacts.apis.io/ranger-ai/terms/ranger-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ranger-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ranger-ai/privacy/ranger-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ranger-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ranger-ai/compliance/ranger-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ranger-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/ranger-ai/eligibility/ranger-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ranger-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ranger-ai/data-license/ranger-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ranger-ai-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Homepage loads a JavaScript‑rendered single‑page app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.rangerx.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Ranger AI, operating as Ranger RFX Inc., provides an AI‑powered intelligence layer for industrial engineering. It helps organizations automate RFP responses, evaluate tenders, and review contracts by extracting answers from technical documents and citing sources. The platform targets procurement automation, engineering document analysis, and enterprise AI applications, delivering accurate, citation‑backed insights to streamline decision‑making in industrial contexts.
image: https://www.rangerx.ai/opengraph-image?06853850e504d81d
layout: provider
modified: '2026-10-21'
name: Ranger AI
nav: Providers
network: true
overview: 'Ranger AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Industrial Engineering, Procurement, and Document Automation.


  Ranger AI''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ranger-ai/ranger-ai-2026-11-03T141924.png
security:
- kind: domain-security
  name: Ranger AI Domain Security
  slug: ranger-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ranger AI Vulnerability Disclosure
  slug: ranger-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Ranger AI Trust Center
  slug: ranger-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: ranger-ai
tags:
- Company
- Artificial Intelligence
- Industrial Engineering
- Procurement
- Document Automation
website: https://rangerx.ai
---
