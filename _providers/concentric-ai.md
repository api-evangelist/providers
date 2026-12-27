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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/concentric-ai/integrations/concentric-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/concentric-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/concentric-ai/llms/concentric-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concentric-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/concentric-ai/well-known/concentric-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/concentric-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/concentric-ai/hosts/concentric-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/concentric-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/concentric-ai/vendors/concentric-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/concentric-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/concentric-ai/security/concentric-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concentric-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.concentric.ai
- group: company
  title: ''
  type: Blog
  url: https://concentric.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://concentric.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://concentric.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://concentric.ai/contact-us/
- group: commercial
  href: https://artifacts.apis.io/concentric-ai/terms/concentric-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concentric-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concentric-ai/privacy/concentric-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concentric-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concentric-ai/eligibility/concentric-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concentric-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/concentric-ai/data-license/concentric-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concentric-ai-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: concentric.ai publishes only a marketing site, an llms.txt and a 44-connector integrations page with no API documentation, docs host or published contract; the only machine surface found, partners.concentric.ai/mcp, answers 403 to anonymous requests.
  evidence:
  - status: 200
    url: https://concentric.ai/llms.txt
  - status: 0
    url: https://docs.concentric.ai/
  - status: 403
    url: https://partners.concentric.ai/mcp
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Concentric AI provides an AI-driven data security governance platform built on its proprietary Semantic Intelligence technology to autonomously discover, classify, monitor, and protect sensitive data across cloud and on-premises environments. The agentless platform spans Data Security Posture Management (DSPM), data loss prevention, data access governance, insider risk detection, and generative-AI data security (covering Claude, ChatGPT, Microsoft Copilot, Google Gemini, and Perplexity), connecting to 40+ data platforms and business applications including Snowflake, Amazon S3, Microsoft 365, Salesforce, ServiceNow, and Google Workspace. Backed by Homebrew, Concentric AI was recognized as a 2026 Gartner Peer Insights Customers' Choice for DSPM.
image: https://concentric.ai/wp-content/uploads/2024/10/concentric-featured.jpg
layout: provider
modified: '2026-11-07'
name: Concentric AI
nav: Providers
network: true
overview: 'Concentric AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Data Security, Data Security Posture Management, and Data Classification.


  Concentric AI''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concentric-ai/concentric-ai-2026-07-25T210225.png
security:
- kind: domain-security
  name: Concentric AI Domain Security
  slug: concentric-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: concentric-ai
tags:
- Company
- Security
- Data Security
- Data Security Posture Management
- Data Classification
- Data Access Governance
- Insider Risk
- Generative AI Security
- Compliance
website: https://www.concentric.ai
---
