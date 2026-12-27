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
  href: https://artifacts.apis.io/latticeflow/security/latticeflow-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/latticeflow-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/latticeflow/llms/latticeflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latticeflow-llms.txt
- group: auth
  href: https://artifacts.apis.io/latticeflow/well-known/latticeflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latticeflow-security.txt
- group: agent
  href: https://artifacts.apis.io/latticeflow/well-known/latticeflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latticeflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/latticeflow/hosts/latticeflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latticeflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/latticeflow/vendors/latticeflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latticeflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/latticeflow/packages/latticeflow-packages.yml
  title: ''
  type: SDKs
  url: packages/latticeflow-packages.yml
- group: build
  href: https://artifacts.apis.io/latticeflow/packages/latticeflow-packages.yml
  title: ''
  type: Packages
  url: packages/latticeflow-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latticeflow.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/latticeflow/security/latticeflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/latticeflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/latticeflow/security/latticeflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latticeflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latticeflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.latticeflow.ai/
- group: company
  title: ''
  type: Blog
  url: https://latticeflow.ai/news
- group: other
  href: https://artifacts.apis.io/latticeflow/privacy/latticeflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latticeflow-privacy-policy.yml
created: '2026-10-21'
description: LatticeFlow AI provides a platform to discover, evaluate, and govern AI risk, offering tools for compliance with regulations such as the EU AI Act, FINMA, and industry standards. Their solutions include risk assessment, bias measurement, and governance frameworks, targeting enterprises seeking to control agentic AI systems. The company emphasizes scientific rigor, backed by ETH Zurich, and serves sectors needing robust AI risk management.
layout: provider
modified: '2026-10-21'
name: LatticeFlow AI
nav: Providers
network: true
overview: 'LatticeFlow AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Governance, Risk Management, and Enterprise.


  LatticeFlow AI''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latticeflow/latticeflow-2026-11-03T134914.png
security:
- kind: domain-security
  name: LatticeFlow AI Domain Security
  slug: latticeflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LatticeFlow AI Vulnerability Disclosure
  slug: latticeflow-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: latticeflow
tags:
- Company
- Artificial Intelligence
- Governance
- Risk Management
- Enterprise
website: https://latticeflow.ai/
---
