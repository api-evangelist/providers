---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Coalition Agentic Access
  operation_count: 7
  slug: coalition-inc-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Partner-gated REST API that brokers and distribution partners use to rate, quote, bind, generate documents (quote PDF, Coalition Risk Assessment, signature bundle, specimen policy), and manage renewal
  name: Coalition Active Insurance API
  slug: active-insurance-api
- baseURL: https://ess-api.coalitioninc.com
  baseurl_source: declared
  conformant_ops: 5
  description: The Cve API from Coalition — 7 operation(s) for cve.
  name: Coalition Cve API
  slug: coalition-inc-cve-api
artifact_total: 19
collections:
- collection_type: open
  name: Coalition Exploit Scoring System API
  slug: open-coalition-ess
- collection_type: open
  name: Coalition Exploit Scoring System Cve API
  slug: open-coalition-inc-cve-api
common:
- group: commercial
  href: https://artifacts.apis.io/coalition-inc/plans/coalition-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coalition-inc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coalition-inc/rate-limits/coalition-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coalition-inc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coalition-inc/finops/coalition-inc-finops.yml
  title: ''
  type: FinOps
  url: finops/coalition-inc-finops.yml
- group: other
  href: https://artifacts.apis.io/coalition-inc/capabilities/coalition-inc-capability-edges.yml
  title: Coalition Business Capability Map
  type: CapabilityMap
  url: capabilities/coalition-inc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coalition-inc/agentic-access/coalition-inc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coalition-inc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coalition-inc/security/coalition-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coalition-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coalition-inc/security/coalition-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coalition-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coalitioninc.com
- group: company
  title: ''
  type: About
  url: https://www.coalitioninc.com/about
- group: other
  title: ''
  type: Products
  url: https://www.coalitioninc.com/cyber-insurance
- group: other
  title: ''
  type: Control
  url: https://www.coalitioninc.com/control
- group: auth
  title: ''
  type: Security
  url: https://www.coalitioninc.com/security
- group: other
  title: ''
  type: ExploitScoringSystem
  url: https://ess.coalitioninc.com
- group: other
  title: ''
  type: BrokerIQ
  url: https://www.coalitioninc.com/brokers/broker-iq
- group: other
  title: ''
  type: API
  url: https://www.coalitioninc.com/brokers/api
- group: company
  title: ''
  type: Partners
  url: https://www.coalitioninc.com/serviceproviders
- group: company
  title: ''
  type: Partnership
  url: https://web.coalitioninc.com/partnership.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.coalitioninc.com/newsroom
- group: other
  title: ''
  type: Announcements
  url: https://www.coalitioninc.com/announcements
- group: company
  title: ''
  type: Blog
  url: https://www.coalitioninc.com/blog
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://www.coalitioninc.com/knowledge-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.coalitioninc.com
- group: company
  title: ''
  type: Careers
  url: https://www.coalitioninc.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.coalitioninc.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coalitioninc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SolveCyberRisk
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCoc7ed_HZrl-Ln4ZCnDsuZA
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/coalitioninc
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coalitioninc
created: '2026-05-25'
description: Coalition is a San Francisco–headquartered cyber insurance and active risk management provider founded in 2017 by Joshua Motta (CEO) and John Hering. Coalition pairs commercial insurance lines — Cyber, Technology Errors & Omissions, Executive Risks (D&O, EPL, Fiduciary, Crime), Miscellaneous Professional Liability, and AI coverage — with a continuous attack-surface monitoring and incident-response platform (Coalition Control, Wirespeed ADR, Coalition Incident Response, Security Awareness Training). The company's underwriting engine is exposed to brokers and distribution partners through the Coalition Active Insurance API, a RESTful surface that supports rate, quote, bind, document generation, renewals, and webhook events across the United States and Canada, with executive risks APIs and additional product lines added over time. Coalition also publishes a public Exploit Scoring System (ESS) API at ess-api.coalitioninc.com that exposes CVE detail, ESS/EPSS/CVSS scoring, exploit
  references (ExploitDB, Metasploit), GitHub repository signals, and Twitter mention timelines for over 200,000 vulnerabilities. Coalition is backed by Allianz X, Valor Equity Partners, Ribbit Capital, Mitsui Sumitomo, Kinetic Partners and other strategic insurers (Allianz, Arch, Ascot, Zurich, Swiss Re, Lloyd's syndicates); it raised a $250M Series F in 2022 at a $5B valuation. The Active Insurance API is partner-gated (no public OpenAPI), but the ESS API is fully public with OpenAPI 3.1, an interactive docs UI, and ReDoc.
examples:
- key_count: 2
  name: Coalition Ess Getcve Example
  slug: coalition-ess-getCve-example
- key_count: 2
  name: Coalition Ess Getesshistory Example
  slug: coalition-ess-getEssHistory-example
- key_count: 2
  name: Coalition Ess Listcves Example
  slug: coalition-ess-listCves-example
- key_count: 2
  name: Coalition Ess Listgithubrepos Example
  slug: coalition-ess-listGithubRepos-example
finops:
- has_sources: false
  method: generated
  name: Coalition Finops
  primary_unit: policy
  service_category: Insurance / Developer API
  slug: coalition-inc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coalition-inc.png
json_schemas:
- name: Coalition ESS CVE
  property_count: 13
  slug: coalition-ess-cve
json_structures:
- name: Coalition Ess Cve Structure
  property_count: 0
  slug: coalition-ess-cve-structure
jsonld:
- class_count: 27
  name: Coalition Inc Context
  property_count: 0
  slug: coalition-inc-context
layout: provider
modified: '2026-05-25'
name: Coalition
nav: Providers
network: true
overview: 'Coalition publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Cve API, and 1 more. Tagged areas include Cyber Insurance, Insurance, Insurtech, Risk Management, and Cybersecurity.


  The Coalition catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Coalition''s developer surface includes engineering blog, YouTube channel, and 27 more developer resources.'
plans:
- name: Coalition Plans Pricing
  plan_count: 3
  slug: coalition-inc-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Coalition Rate Limits
  slug: coalition-inc-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Coalition — coalition ess rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 5
  slug: coalition-ess-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Coalition — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: coalition-inc-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 16.6
      score: 16.2
      weight: 0.15
    base: 36.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 74.4
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/coalition-inc/coalition-inc-2026-06-20T174644.png
security:
- kind: domain-security
  name: Coalition Domain Security
  slug: coalition-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coalition Vulnerability Disclosure
  slug: coalition-inc-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: coalition-inc
tags:
- Cyber Insurance
- Insurance
- Insurtech
- Risk Management
- Cybersecurity
- Vulnerability Management
- CVE
- Exploit Scoring
- Threat Intelligence
- Incident Response
- Attack Surface Management
- Brokerage
- MGA
- Executive Risks
- Technology E&O
- Active Insurance
website: https://www.coalitioninc.com
---
