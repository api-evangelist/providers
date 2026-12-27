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
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/stuut/integrations/stuut-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stuut-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.stuut.co/
- group: agent
  href: https://artifacts.apis.io/stuut/llms/stuut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stuut-llms.txt
- group: other
  href: https://artifacts.apis.io/stuut/hosts/stuut-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stuut-hosts.yml
- group: other
  href: https://artifacts.apis.io/stuut/vendors/stuut-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stuut-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stuut/security/stuut-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stuut-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stuut/security/stuut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stuut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stuut.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.stuut.ai/blog
- group: company
  title: ''
  type: Blog
  url: https://www.stuut.ai/dev-blog
- group: company
  title: ''
  type: Partners
  url: https://www.stuut.ai/partnerships
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stuut.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stuut.ai/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/stuut-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stuut
- group: other
  title: ''
  type: X
  url: https://x.com/StuutAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@StuutTechnologies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.stuut.ai/privacy-policy
created: '2026-12-23'
description: Stuut (Stuut, Inc., also Stuut Technologies) builds an AI coworker for B2B order-to-cash. A team of specialized agents emails, texts and calls customers to collect receivables, matches payments to invoices (cash application), documents and routes disputes and deductions, offers payment options, submits invoices to AP portals such as Ariba, Coupa and Taulia, and answers questions over AR data (Ask Stuut). It connects to ERPs including SAP, Oracle, NetSuite and Microsoft Dynamics and ingests data via Snowflake data sharing. Stuut publishes no public developer API; its Series B was led by Insight Partners.
image: https://cdn.prod.website-files.com/6a071561c8d2a321a5d0a044/6a07419e7826e9c19b955997_stuut-webclip.png
layout: provider
modified: '2026-12-23'
name: Stuut
nav: Providers
network: true
overview: 'Stuut is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounts Receivable, Order-to-Cash, Collection, and Cash Application.


  Stuut''s developer surface includes engineering blog, YouTube channel, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stuut Domain Security
  slug: stuut-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Stuut Trust Center
  slug: stuut-trust-center
  summary_line: SOC 2, GDPR, ISO 27001:2022, HIPAA
slug: stuut
tags:
- Company
- Accounts Receivable
- Order-to-Cash
- Collection
- Cash Application
- Artificial Intelligence
- AI Agents
- Fintech
website: https://www.stuut.ai/
---
