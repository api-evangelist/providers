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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flair-labs/llms/flair-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flair-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/flair-labs/hosts/flair-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flair-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/flair-labs/vendors/flair-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flair-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flairlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flairlabs.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://flairlabs.ai/blog
- group: auth
  href: https://artifacts.apis.io/flair-labs/security/flair-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flair-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flairlabs.ai/
coverage:
  checked: '2026-12-16'
  detail: Flair Labs' website provides product information but no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://www.flairlabs.ai/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Flair Labs provides AI-powered voice assistants for mortgage lenders, automating borrower outreach, lead nurturing, and loan processing. Their platform enables 24/7 voice, SMS, and email interactions, boosting connection rates and reducing dialing hours while integrating with major CRMs like Salesforce and HubSpot.
layout: provider
modified: '2026-12-16'
name: Flair Labs
nav: Providers
network: true
overview: 'Flair Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Mortgage, Automation, and CRM.


  Flair Labs'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 17.9
      score: 10.2
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flair Labs Domain Security
  slug: flair-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flair-labs
tags:
- Company
- Voice AI
- Mortgage
- Automation
- CRM
- Fintech
website: https://www.flairlabs.ai/
---
