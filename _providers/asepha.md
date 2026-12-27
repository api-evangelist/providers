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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/asepha/llms/asepha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asepha-llms.txt
- group: other
  href: https://artifacts.apis.io/asepha/hosts/asepha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asepha-hosts.yml
- group: build
  href: https://artifacts.apis.io/asepha/integrations/asepha-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/asepha-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/asepha/vendors/asepha-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asepha-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asepha/security/asepha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asepha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asepha.ai/
- group: company
  title: ''
  type: About
  url: https://asepha.ai/company
- group: company
  title: ''
  type: Blog
  url: https://asepha.ai/insights
- group: other
  title: ''
  type: CaseStudies
  url: https://asepha.ai/casestudies
- group: company
  title: ''
  type: Careers
  url: https://asepha.ai/careers
- group: operate
  title: ''
  type: Support
  url: https://asepha.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asepha.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asepha.ai/tos
- group: auth
  title: ''
  type: Compliance
  url: https://asepha.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/asepha/
- group: commercial
  href: https://artifacts.apis.io/asepha/terms/asepha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asepha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asepha/privacy/asepha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asepha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asepha/compliance/asepha-compliance.yml
  title: ''
  type: Attestations
  url: compliance/asepha-compliance.yml
- group: other
  href: https://artifacts.apis.io/asepha/eligibility/asepha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asepha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asepha/ai-preferences/asepha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asepha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asepha/data-license/asepha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asepha-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Asepha provides no public API, developer portal, or specifications.
  evidence:
  - status: 200
    url: https://asepha.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Asepha is an AI workflow automation platform built specifically for pharmacies, positioning itself as "the context graph for the therapy-start journey" with a stated vision to make medication delays impossible. Its AI agents automate repetitive pharmacy operations across automated prescription data entry, back-office work, 340B management (TPA matching, accruals, purchase-order automation), medication reconciliation (Best Possible Medication History), a conversational voice call assistant, benefits verification and prior-authorization (BV/PA) automation, REMS compliance reporting, and medication therapy review. The company reports outcomes such as a 32% reduction in manual labour cost within one month and tasks completed 4x faster than baseline. Asepha is SOC 2 Type 2 certified and HIPAA compliant, with AES-256 encryption at rest. Founded by CEO Eunice Wu, PharmD and CTO Can Uncu, the company operates from New York, NY and Toronto, ON, and is a Techstars portfolio company. This
  profile is maintained in the API Evangelist network; Asepha publishes no public API, developer portal, or specifications at this time.
image: https://asepha.ai/images/webclip.png
layout: provider
modified: '2026-07-18'
name: Asepha
nav: Providers
network: true
overview: 'Asepha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Artificial Intelligence, and Workflow Automation.


  Asepha''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 12.1
      score: 12.3
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asepha/asepha-2026-07-25T201409.png
security:
- kind: domain-security
  name: Asepha Domain Security
  slug: asepha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asepha
tags:
- Company
- Healthcare
- Pharmacy
- Artificial Intelligence
- Workflow Automation
- AI Agents
- Medication Management
- Healthcare Compliance
website: https://www.asepha.ai/
---
