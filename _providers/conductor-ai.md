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
- group: auth
  href: https://artifacts.apis.io/conductor-ai/security/conductor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conductor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conductorai.com
- group: company
  title: ''
  type: Blog
  url: https://www.conductorai.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.conductorai.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conductorai.com/legal/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conductorai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conductor-ai/
- group: auth
  href: https://artifacts.apis.io/conductor-ai/security/conductor-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conductor-ai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://conductorai.notion.site/Vulnerability-Reporting-b0c6fe4fec9a40cc8bd7190f701ba716
- group: design
  href: https://artifacts.apis.io/conductor-ai/conformance/conductor-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conductor-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.conductorai.com
- group: commercial
  href: https://artifacts.apis.io/conductor-ai/terms/conductor-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conductor-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conductor-ai/compliance/conductor-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conductor-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/conductor-ai/eligibility/conductor-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conductor-ai-eligibility.yml
created: '2026-07-17'
description: Conductor AI (ConductorAI) is a defense- and intelligence-focused artificial intelligence company that turns disparate policy documents and organizational knowledge into agentic decision trees to accelerate document approvals and complex regulated workflows. Its Conduit platform combines agentic search across structured and unstructured data (Office documents, HTML, images, and video), workflow orchestration that encodes policy and expertise into AI-augmented decision steps, and review-and-collaboration tooling for redactions and compliance checks. Applications include ITAR/EAR export-control review, e-discovery and investigations, security-classification review, FOIA processing, and foreign-disclosure decisions. Conductor AI serves U.S. government and commercial customers and is backed by Lux Capital and Andreessen Horowitz. The company exposes no public developer API; integration is delivered as an enterprise platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conductor-ai.png
layout: provider
modified: '2026-07-18'
name: Conductor AI
nav: Providers
network: true
overview: 'Conductor AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gov Ai, Artificial Intelligence, Defense, and Government.


  Conductor AI''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.0
      facet: regulatory
      mean: 13.3
      score: 26.6
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 17.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conductor-ai/conductor-ai-2026-07-25T210242.png
security:
- kind: domain-security
  name: Conductor AI Domain Security
  slug: conductor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Conductor AI Vulnerability Disclosure
  slug: conductor-ai-vulnerability-disclosure
  summary_line: disclosure policy published
slug: conductor-ai
tags:
- Company
- Gov Ai
- Artificial Intelligence
- Defense
- Government
- National Security
- Compliance
- Workflow Automation
- Document Review
- AI Agents
website: https://www.conductorai.com
---
