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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://hellopatient.com
- group: other
  title: ''
  type: Product
  url: https://hellopatient.com/product
- group: company
  title: ''
  type: About
  url: https://hellopatient.com/about
- group: company
  title: ''
  type: Blog
  url: https://hellopatient.com/blog
- group: other
  title: ''
  type: CaseStudies
  url: https://hellopatient.com/case-studies
- group: start
  title: ''
  type: SignUp
  url: https://hellopatient.com/schedule
- group: operate
  title: ''
  type: Support
  url: mailto:hello@hellopatient.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellopatient.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/hellopatient
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hello-patient/
- group: auth
  href: https://artifacts.apis.io/hello-patient/conformance/hello-patient-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hello-patient-conformance.yml
- group: design
  href: https://artifacts.apis.io/hello-patient/conformance/hello-patient-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hello-patient-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hello-patient/security/hello-patient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-patient-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hello-patient/llms/hello-patient-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hello-patient-llms.txt
- group: other
  href: https://artifacts.apis.io/hello-patient/privacy/hello-patient-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hello-patient-privacy-policy.yml
created: '2026-07-17'
description: Hello Patient builds AI agents (branded "Mia") for patient conversations across voice, text, and web chat, helping healthcare practices automate their front office, back office, and patient-growth workflows. Mia handles 24/7 appointment scheduling, insurance verification, and patient intake on the front office; revenue-cycle (RCM) follow-up and no-show recovery on the back office; and lead conversion, patient recall, and targeted outreach for growth. The platform serves dentistry, dermatology, ENT, mental health, optometry, primary care, urgent care, veterinary, and consumer-health practices, and integrates with EHR and practice systems including ModMed, AdvancedMD, NextGen, eClinicalWorks, Athena Health, Veradigm, Zenoti, and others. Hello Patient is HIPAA compliant and SOC 2 Type 2 certified. It is backed by 8VC and Scale Venture Partners. No public developer API is documented at this time; this profile is maintained by the API Evangelist network.
image: https://cdn.prod.website-files.com/67363ec98e673c430a5d5eeb/6871773ed05ac7f7b4c6f785_OG%20-%20Home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hellopatient.com over HTTP.
  name: Hello Patient MCP Server
  slug: hello-patient
modified: '2026-07-19'
name: Hello Patient
nav: Providers
network: true
overview: 'Hello Patient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Conversational AI, and Patient Engagement.


  Hello Patient''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 15.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 15.4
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hello-patient/hello-patient-2026-07-25T220926.png
security:
- kind: domain-security
  name: Hello Patient Domain Security
  slug: hello-patient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hello-patient
tags:
- Company
- Healthcare
- Artificial Intelligence
- Conversational AI
- Patient Engagement
- Healthcare Automation
- Voice Agents
- Revenue Cycle Management
- HIPAA
- EHR Integration
website: https://hellopatient.com
---
