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
  href: https://artifacts.apis.io/deepsee-ai/llms/deepsee-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepsee-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/deepsee-ai/hosts/deepsee-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepsee-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepsee-ai/vendors/deepsee-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepsee-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepsee.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepsee.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://deepsee.ai/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://deepsee.ai/team/
- group: company
  title: ''
  type: Blog
  url: https://deepsee.ai/blog/
- group: auth
  href: https://artifacts.apis.io/deepsee-ai/security/deepsee-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepsee-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepsee.ai
coverage:
  checked: '2026-11-30'
  detail: DeepSee.ai's website provides no public developer documentation or API reference, indicating no developer program.
  evidence:
  - status: 200
    url: https://deepsee.ai
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: DeepSee.ai provides AI orchestration solutions for financial services, offering specialized blueprints that combine deep financial expertise with advanced automation. Their platform automates banking processes such as loan processing and trade settlements, delivering knowledge mining at scale and trusted AI agents that enhance operational efficiency for banks and financial institutions.
image: https://deepsee.ai/wp-content/uploads/2025/06/deepsee-card-2.jpg
layout: provider
modified: '2026-11-30'
name: DeepSee.ai
nav: Providers
network: true
overview: 'DeepSee.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Financial Services, Automation, Banking, and Enterprise.


  DeepSee.ai''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.4
      score: 8.2
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DeepSee.ai Domain Security
  slug: deepsee-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepsee-ai
tags:
- Artificial Intelligence
- Financial Services
- Automation
- Banking
- Enterprise
website: https://deepsee.ai
---
