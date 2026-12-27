---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Home Depot Agentic Access
  operation_count: 1
  slug: home-depot-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.homedepot.com
  baseurl_source: declared
  description: Retail operations
  name: home-depot Retail API
  phrasing_intents:
  - id: getStatus
    intent: Check the API status
    question: Is the Home Depot API up and responding right now?
  phrasing_ops: 1
  slug: home-depot-retail-api
artifact_total: 10
collections:
- collection_type: open
  name: Home Depot API
  slug: open-home-depot-home-depot-api
- collection_type: open
  name: Home Depot Retail API
  slug: open-home-depot-retail-api
common:
- group: design
  href: https://artifacts.apis.io/home-depot/rules/home-depot-rules.yml
  title: ''
  type: Spectral
  url: rules/home-depot-rules.yml
- group: design
  href: https://artifacts.apis.io/home-depot/vocabulary/home-depot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/home-depot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/home-depot/errors/home-depot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/home-depot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/home-depot/conformance/home-depot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/home-depot-conformance.yml
- group: other
  href: https://artifacts.apis.io/home-depot/overlays/home-depot-retail-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/home-depot-retail-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/home-depot/well-known/home-depot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/home-depot-well-known.yml
- group: other
  href: https://artifacts.apis.io/home-depot/hosts/home-depot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/home-depot-hosts.yml
- group: build
  href: https://artifacts.apis.io/home-depot/integrations/home-depot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/home-depot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/home-depot/vendors/home-depot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/home-depot-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/home-depot/plans/home-depot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/home-depot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/home-depot/rate-limits/home-depot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/home-depot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/home-depot/finops/home-depot-finops.yml
  title: ''
  type: FinOps
  url: finops/home-depot-finops.yml
- group: company
  title: ''
  type: Website
  url: https://homedepot.com
- group: agent
  href: https://artifacts.apis.io/home-depot/agentic-access/home-depot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/home-depot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/home-depot/security/home-depot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/home-depot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/home-depot/authentication/home-depot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/home-depot-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homedepot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-home-depot
coverage:
  checked: '2026-12-09'
  detail: API endpoints such as https://api.homedepot.com/graphql return 403, indicating authentication required
  evidence:
  - status: 403
    url: https://api.homedepot.com/graphql
  reason: auth-required
  state: gated
description: The Home Depot is the world's largest home improvement retailer, offering a vast selection of tools, building materials, appliances, garden supplies, and professional services. It operates thousands of stores across the United States, Canada, and Mexico, and provides robust e‑commerce platforms, mobile apps, and in‑store experiences for DIY enthusiasts, contractors, and homeowners alike, emphasizing quality, convenience, and customer service.
finops:
- has_sources: true
  method: generated
  name: The Home Depot Finops
  primary_unit: varies
  service_category: Retail / E-Commerce
  slug: home-depot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/home-depot.png
layout: provider
modified: '2026-09-16'
name: The Home Depot
nav: Providers
network: true
overview: 'The Home Depot publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: home-depot Retail API. Tagged areas include Fortune 100, Retail, Home Improvement, DIY, and Construction.


  The The Home Depot catalog on APIs.io includes 1 Spectral governance ruleset.


  The Home Depot''s developer surface includes authentication and 17 more developer resources.'
plans:
- name: The Home Depot Plans Pricing
  plan_count: 1
  slug: home-depot-plans-pricing
press:
- date: ''
  title: The Home Depot Launches AI-Powered Material Lists to ...
  url: https://corporate.homedepot.com/news/company/home-depot-launches-ai-powered-material-lists-help-pros-save-time-building-complete
- date: ''
  title: 'Home Depot Uses AI Agents: 10 Ways to Use AI [In-Depth ...'
  url: https://www.klover.ai/home-depot-uses-ai-agents-10-ways-to-use-ai-in-depth-analysis-2025/
- date: ''
  title: The Home Depot and Google Cloud Launch Agentic AI ...
  url: https://corporate.homedepot.com/news/partnerships/home-depot-and-google-cloud-launch-agentic-ai-tools-help-customers-and-associates
- date: ''
  title: The Home Depot Delivers Customer Support Four Times ...
  url: https://www.prnewswire.com/news-releases/the-home-depot-delivers-customer-support-four-times-faster-using-google-clouds-gemini-enterprise-for-customer-experience-302749232.html
- date: ''
  title: The Home Depot Introduces Magic Apron, a Suite of ...
  url: https://ir.homedepot.com/news-releases/2025/03-06-2025-130241718
random_paper: 10
rate_limits:
- limit_count: 1
  name: The Home Depot Rate Limits
  slug: home-depot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: The Home Depot API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: home-depot-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.42
  coverage:
    artifact_dirs: 26
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/home-depot/home-depot-2026-06-20T182823.png
security:
- kind: authentication
  name: The Home Depot Authentication
  slug: home-depot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: The Home Depot Domain Security
  slug: home-depot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: home-depot
tags:
- Fortune 100
- Retail
- Home Improvement
- DIY
- Construction
- E-Commerce
website: https://homedepot.com
---
