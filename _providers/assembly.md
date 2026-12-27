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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/assembly/security/assembly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assembly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/assembly/security/assembly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assembly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assembly/security/assembly-trust-center.yml
  title: ''
  type: Compliance
  url: security/assembly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assembly/security/assembly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assembly-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.joinassembly.com/security-policy
- group: design
  href: https://artifacts.apis.io/assembly/lifecycle/assembly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/assembly-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.joinassembly.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinassembly.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.joinassembly.com
- group: company
  title: ''
  type: Blog
  url: https://www.joinassembly.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinassembly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinassembly.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.joinassembly.com/book-demo
- group: company
  title: ''
  type: Website
  url: https://www.joinassembly.com
- group: commercial
  href: https://artifacts.apis.io/assembly/terms/assembly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assembly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assembly/privacy/assembly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assembly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assembly/compliance/assembly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assembly-compliance.yml
- group: other
  href: https://artifacts.apis.io/assembly/eligibility/assembly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assembly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assembly/ai-preferences/assembly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assembly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assembly/data-license/assembly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assembly-data-license.yml
created: '2026-07-17'
description: Assembly (joinassembly.com, by Quantum Workplace) is an employee recognition, rewards, and engagement platform that helps organizations celebrate achievements, run peer-to-peer recognition, milestone and anniversary celebrations, custom awards, challenges, and an integrated rewards catalog to build company culture. Assembly connects to the HR and communications stack through 80+ prebuilt integrations (Slack, Microsoft Teams, BambooHR, Workday, ADP, Rippling, Okta, Google Workspace, and more). Assembly does not publish a self-service developer REST API; integration is via its prebuilt connector catalog. It was surfaced in the API Evangelist network as a portfolio company of Homebrew, Union Square Ventures, and Y Combinator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assembly.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.joinassembly.com over HTTP.
  name: Assembly MCP Server
  slug: assembly
modified: '2026-07-18'
name: Assembly
nav: Providers
network: true
overview: 'Assembly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Employee Recognition, Employee Engagement, and Rewards.


  Assembly''s developer surface includes pricing, support, engineering blog, signup flow, and 16 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    base: 22.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 23.8
  previous_composite: 23.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assembly/assembly-2026-07-25T201440.png
security:
- kind: domain-security
  name: Assembly Domain Security
  slug: assembly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Assembly Vulnerability Disclosure
  slug: assembly-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Assembly Trust Center
  slug: assembly-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS Level 1, GDPR, CCPA
slug: assembly
tags:
- Company
- Developer Tools
- Employee Recognition
- Employee Engagement
- Rewards
- Human Resources
- Workplace
- Software-as-a-Service
- Integration
- Loyalty & Incentives
website: https://www.joinassembly.com
---
