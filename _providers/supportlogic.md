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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/supportlogic/plans/supportlogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supportlogic-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.supportlogic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.supportlogic.com/resources/techguides/
- group: operate
  title: ''
  type: Support
  url: https://support.supportlogic.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.supportlogic.com/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supportlogic.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supportlogic.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supportlogic.com/master-service-agreement/
- group: agent
  href: https://artifacts.apis.io/supportlogic/mcp/supportlogic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supportlogic-mcp.yml
- group: auth
  href: https://artifacts.apis.io/supportlogic/authentication/supportlogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supportlogic-authentication.yml
- group: design
  href: https://artifacts.apis.io/supportlogic/conformance/supportlogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supportlogic-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.supportlogic.com/security/
- group: auth
  href: https://artifacts.apis.io/supportlogic/security/supportlogic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supportlogic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supportlogic/security/supportlogic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supportlogic-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.supportlogic.com/security/
- group: auth
  href: https://artifacts.apis.io/supportlogic/security/supportlogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supportlogic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/supportlogic/llms/supportlogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supportlogic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/supportlogic/terms/supportlogic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supportlogic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supportlogic/privacy/supportlogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supportlogic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supportlogic/compliance/supportlogic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supportlogic-compliance.yml
- group: other
  href: https://artifacts.apis.io/supportlogic/eligibility/supportlogic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supportlogic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/supportlogic/data-license/supportlogic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supportlogic-data-license.yml
created: '2026-07-17'
description: SupportLogic is an enterprise AI infrastructure company for customer experience and support operations. Its Service Experience Data Cloud normalizes support data across cases, chat, and voice and enriches it with AI-driven sentiment and predictive signals, while ambient AI agents predict and prevent escalations, detect sentiment, automate case routing, draft replies and knowledge-base articles, and coach support teams. SupportLogic layers on top of existing ticketing/CRM stacks (Salesforce, Zendesk, Freshdesk, ServiceNow, Jira) and exposes its intelligence to AI clients through a first-party hosted MCP server that works with Claude, ChatGPT, and enterprise applications. Surfaced as a portfolio company of General Catalyst and Sierra Ventures and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supportlogic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.supportlogic.com over HTTP; 16 tools listed.
  name: Supportlogic MCP Server
  slug: supportlogic
modified: '2026-07-21'
name: Supportlogic
nav: Providers
network: true
overview: 'Supportlogic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Customer Experience, Artificial Intelligence, and Service Experience.


  Supportlogic''s developer surface includes documentation, support, engineering blog, pricing, authentication, and 17 more developer resources.'
plans:
- name: Supportlogic Plans Pricing
  plan_count: 4
  slug: supportlogic-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 33.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supportlogic/supportlogic-2026-09-02T161307.png
security:
- kind: authentication
  name: Supportlogic Authentication
  slug: supportlogic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Supportlogic Domain Security
  slug: supportlogic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Supportlogic Vulnerability Disclosure
  slug: supportlogic-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Supportlogic Trust Center
  slug: supportlogic-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, HIPAA, GDPR, CCPA, FIPS 140-2
slug: supportlogic
tags:
- Company
- Customer Service
- Customer Experience
- Artificial Intelligence
- Service Experience
- Sentiment Analysis
- Escalation Management
- MCP
- Software-as-a-Service
website: https://www.supportlogic.com/
---
