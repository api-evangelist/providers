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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://agency.inc
- group: company
  title: ''
  type: Blog
  url: https://www.agency.inc/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agency.inc/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agency.inc/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agency-inc
- group: auth
  title: ''
  type: Security
  url: https://www.agency.inc/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.agency.inc/security
- group: auth
  href: https://artifacts.apis.io/agency/security/agency-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agency-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agency/security/agency-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agency-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agency/security/agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agency-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/agency/terms/agency-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agency-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agency/privacy/agency-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agency-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agency/compliance/agency-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agency-compliance.yml
- group: other
  href: https://artifacts.apis.io/agency/eligibility/agency-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agency-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agency/ai-preferences/agency-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agency-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agency/data-license/agency-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agency-data-license.yml
created: '2026-07-17'
description: Agency (agency.inc) builds Kai, an autonomous AI co-worker for customer success — an AI agent that works a company's entire book of B2B SaaS accounts, monitoring product usage, surfacing churn and expansion signals early, and running personalized onboarding, adoption, and renewal outreach so revenue and customer-success teams have command over their book. Agency raised a $20M Series A led by Menlo Ventures with participation from Sequoia Capital, Felicis, Snowflake Ventures, and Databricks Ventures. It is a demo-led enterprise product and does not currently publish a public API or developer program; this profile captures its identity and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agency.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agency.inc over HTTP.
  name: Agency MCP Server
  slug: agency
modified: '2026-07-17'
name: Agency
nav: Providers
network: true
overview: 'Agency is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Success, and Software-as-a-Service.


  Agency''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 14.3
  previous_composite: 18.5
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/agency/agency-2026-07-25T181758.png
security:
- kind: domain-security
  name: Agency Domain Security
  slug: agency-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agency Vulnerability Disclosure
  slug: agency-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Agency Trust Center
  slug: agency-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: agency
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Success
- Software-as-a-Service
- Revenue Operations
website: https://agency.inc
---
