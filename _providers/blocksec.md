---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BlockSec provides a Web3 security and compliance API suite covering AML, smart contract auditing, and threat detection.
  name: BlockSec API
  slug: blocksec-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/blocksec/plans/blocksec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blocksec-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blocksec/llms/blocksec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocksec-llms.txt
- group: agent
  href: https://artifacts.apis.io/blocksec/well-known/blocksec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blocksec-well-known.yml
- group: other
  href: https://artifacts.apis.io/blocksec/hosts/blocksec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blocksec-hosts.yml
- group: other
  href: https://artifacts.apis.io/blocksec/vendors/blocksec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blocksec-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blocksec.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://blocksec.com/phalcon/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blocksec.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://blocksec.com/aml/pricing-affordable-crypto-aml-compliance-tool-small-vasp
- group: company
  title: ''
  type: Newsroom
  url: https://blocksec.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.blocksec.com/phalcon/network/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blocksecteam
- group: auth
  href: https://artifacts.apis.io/blocksec/security/blocksec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocksec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blocksec.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blocksec.com
- group: company
  title: ''
  type: Blog
  url: https://blocksec.com/blog
- group: commercial
  href: https://artifacts.apis.io/blocksec/terms/blocksec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blocksec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blocksec/privacy/blocksec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blocksec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blocksec/eligibility/blocksec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blocksec-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blocksec/ai-preferences/blocksec-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blocksec-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blocksec/data-license/blocksec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blocksec-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blocksecteam/web3-companion
created: '2026-09-29'
description: BlockSec is a Web3 security and compliance platform offering smart contract audits, infrastructure audits, blockchain penetration testing, AML/CFT compliance tools, and real‑time threat detection. Founded to protect decentralized applications and crypto enterprises, BlockSec provides a suite of products including Phalcon Security, Phalcon Compliance, MetaSleuth, and a public intelligence network for illicit fund monitoring.
image: https://assets.blocksec.com/image/1710749481735-4.jpg
layout: provider
modified: '2026-09-29'
name: BlockSec
nav: Providers
network: true
overview: 'BlockSec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Blockchain, Web3, Compliance, and Auditing.


  BlockSec''s developer surface includes pricing, documentation, engineering blog, and 19 more developer resources.'
plans:
- name: BlockSec Plans Pricing
  plan_count: 5
  slug: blocksec-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 27.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blocksec/blocksec-2026-11-03T122016.png
security:
- kind: domain-security
  name: BlockSec Domain Security
  slug: blocksec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blocksec
tags:
- Security
- Blockchain
- Web3
- Compliance
- Auditing
website: https://blocksec.com/
---
