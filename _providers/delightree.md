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
  href: https://artifacts.apis.io/delightree/security/delightree-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/delightree-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/delightree/security/delightree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delightree-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.delightree.com/security
- group: company
  title: ''
  type: Website
  url: https://www.delightree.com/
- group: docs
  title: ''
  type: Documentation
  url: https://8332146.hs-sites.com/en/knowledgebase
- group: operate
  title: ''
  type: HelpCenter
  url: https://8332146.hs-sites.com/en/knowledgebase
- group: operate
  title: ''
  type: Support
  url: https://www.delightree.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.delightree.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.delightree.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.delightree.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.delightree.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delightree.com/privacy
- group: commercial
  href: https://artifacts.apis.io/delightree/terms/delightree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delightree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delightree/privacy/delightree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delightree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delightree/eligibility/delightree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delightree-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/delightree/data-license/delightree-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/delightree-data-license.yml
created: '2026-07-17'
description: Delightree is an AI-powered franchise operations platform that consolidates franchise management into a single operating system for headquarters and location teams. It combines a centralized knowledge base, interactive training, task management, forms and checklists, audits, a location launcher for opening new stores, team communication, and reporting so franchisors can standardize and enforce standard operating procedures across every location. The platform is built around frontline franchisee adoption and serves 150+ franchise brands across food and beverage, fitness, wellness, home services, and other multi-unit, regulated sectors. Backed by Accel; profiled in the API Evangelist network. No public developer API or documentation program was found during enrichment (2026-07-18).
image: https://www.delightree.com/opengraph-image?40c2ab40597d016e
layout: provider
modified: '2026-07-18'
name: Delightree
nav: Providers
network: true
overview: 'Delightree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Franchise Management, Task Management, and Training.


  Delightree''s developer surface includes documentation, support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delightree/delightree-2026-07-25T211647.png
security:
- kind: domain-security
  name: Delightree Domain Security
  slug: delightree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Delightree Vulnerability Disclosure
  slug: delightree-vulnerability-disclosure
  summary_line: no policy recorded
slug: delightree
tags:
- Company
- Productivity
- Franchise Management
- Task Management
- Training
- Knowledge Base
- Software-as-a-Service
website: https://www.delightree.com/
---
