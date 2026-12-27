---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://clickshealth.com/security
- group: auth
  href: https://artifacts.apis.io/clickshealth-com/authentication/clickshealth-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickshealth-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/clickshealth-com/llms/clickshealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickshealth-com-llms.txt
- group: other
  href: https://artifacts.apis.io/clickshealth-com/a2a/clickshealth-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clickshealth-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/clickshealth-com/well-known/clickshealth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clickshealth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clickshealth-com/hosts/clickshealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickshealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clickshealth-com/vendors/clickshealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clickshealth-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://clickshealth.com/status
- group: auth
  title: ''
  type: Security
  url: https://clickshealth.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://clickshealth.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clickshealth.com/api/introduction
- group: auth
  href: https://artifacts.apis.io/clickshealth-com/security/clickshealth-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clickshealth-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clickshealth-com/security/clickshealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickshealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clickshealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.clickshealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clickshealth.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://clickshealth.com/guides/how-to-choose-your-first-ai-workflow
- group: company
  title: ''
  type: Blog
  url: https://clickshealth.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clickshealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clickshealth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/clickshealth-com/terms/clickshealth-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clickshealth-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clickshealth-com/privacy/clickshealth-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clickshealth-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clickshealth-com/compliance/clickshealth-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clickshealth-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/clickshealth-com/eligibility/clickshealth-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clickshealth-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.clickshealth.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.clickshealth.com/.well-known/skills/index.json
created: '2026-10-24'
description: Clicks Health provides AI-driven automation for revenue cycle management in healthcare, offering solutions for patient access, prior authorization, claims and denials, and repetitive workflow automation. Their platform integrates with existing EHR and payer systems to streamline processes, reduce manual effort, and improve financial outcomes for providers.
image: https://clickshealth.com/opengraph-image?32c67500ac68fcb9
layout: provider
modified: '2026-10-24'
name: Clicks
nav: Providers
network: true
overview: 'Clicks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Revenue Cycle Management, and Automation.


  Clicks'' developer surface includes authentication, changelog, API reference, documentation, getting-started guide, engineering blog, and 20 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 55.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clickshealth-com/clickshealth-com-2026-11-03T124419.png
security:
- kind: authentication
  name: Clicks Authentication
  slug: clickshealth-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clicks Domain Security
  slug: clickshealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clicks Trust Center
  slug: clickshealth-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: clickshealth-com
tags:
- Company
- Healthcare
- Artificial Intelligence
- Revenue Cycle Management
- Automation
website: https://clickshealth.com/
---
