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
    error_semantics: false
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
    pagination_ratio: false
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
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Arthur J. Gallagher Agentic Access
  operation_count: 4
  slug: arthur-j-gallagher-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: API for integrating with Gallagher Bassett claims management services. Gallagher Bassett is a global third-party claims administrator and subsidiary of Arthur J. Gallagher, providing workers compensat
  name: Gallagher Bassett Claims Management API
  slug: gallagher-bassett-api
- baseURL: https://localhost:8904/api
  baseurl_source: declared
  description: Manage access control groups.
  name: Arthur J. Gallagher Access Groups API
  slug: arthur-j-gallagher-access-groups-api
- baseURL: https://localhost:8904/api
  baseurl_source: declared
  description: Monitor and manage security alarms.
  name: Arthur J. Gallagher Alarms API
  slug: arthur-j-gallagher-alarms-api
- baseURL: https://localhost:8904/api
  baseurl_source: declared
  description: Manage cardholders in the security system.
  name: Arthur J. Gallagher Cardholders API
  slug: arthur-j-gallagher-cardholders-api
- baseURL: https://localhost:8904/api
  baseurl_source: declared
  description: Retrieve security events and audit logs.
  name: Arthur J. Gallagher Events API
  slug: arthur-j-gallagher-events-api
artifact_total: 26
collections:
- collection_type: open
  name: Gallagher Command Centre REST Access Groups API
  slug: open-arthur-j-gallagher-access-groups-api
- collection_type: open
  name: Gallagher Command Centre REST Access Groups Alarms API
  slug: open-arthur-j-gallagher-alarms-api
- collection_type: open
  name: Gallagher Command Centre REST Access Groups Cardholders API
  slug: open-arthur-j-gallagher-cardholders-api
- collection_type: open
  name: Gallagher Command Centre REST Access Groups Events API
  slug: open-arthur-j-gallagher-events-api
- collection_type: open
  name: Gallagher Command Centre REST API
  slug: open-gallagher-command-centre-api
common:
- group: commercial
  href: https://artifacts.apis.io/arthur-j-gallagher/plans/arthur-j-gallagher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arthur-j-gallagher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arthur-j-gallagher/rate-limits/arthur-j-gallagher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arthur-j-gallagher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arthur-j-gallagher/finops/arthur-j-gallagher-finops.yml
  title: ''
  type: FinOps
  url: finops/arthur-j-gallagher-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.gallagherbassett.com/blog/
- group: other
  href: https://artifacts.apis.io/arthur-j-gallagher/capabilities/arthur-j-gallagher-capability-edges.yml
  title: Arthur J. Gallagher Business Capability Map
  type: CapabilityMap
  url: capabilities/arthur-j-gallagher-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/arthur-j-gallagher/agentic-access/arthur-j-gallagher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arthur-j-gallagher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arthur-j-gallagher/security/arthur-j-gallagher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arthur-j-gallagher-domain-security.yml
- group: start
  title: Arthur J. Gallagher Website
  type: Portal
  url: https://www.ajg.com/
- group: docs
  title: Gallagher Security Developer Docs
  type: Documentation
  url: https://gallaghersecurity.github.io/
- group: start
  title: Gallagher Bassett Developer Portal
  type: Portal
  url: https://developer.gallagherbassett.com/
- group: build
  title: Gallagher Security GitHub
  type: GitHubOrganization
  url: https://github.com/GallagherSecurity
created: '2025-03-01'
description: Arthur J. Gallagher & Co. is a global insurance brokerage, risk management, and consulting firm headquartered in Rolling Meadows, Illinois. The company provides insurance brokerage, risk management, employee benefits, and retirement services to clients worldwide. Its subsidiaries include Gallagher Security (which offers the Command Centre REST API for physical security integration) and Gallagher Bassett (which offers claims management APIs for third-party claims administration). Arthur J. Gallagher serves clients in over 130 countries through its international network of brokers and offices.
features:
- description: Full REST API for integrating with Gallagher's Command Centre physical security system, enabling access control, alarm management, visitor tracking, and event monitoring from third-party applications.
  name: Command Centre REST API
- description: Internet-based secure connectivity to Command Centre servers, enabling remote integration without VPN through the Gallagher Cloud API Gateway.
  name: Cloud API Gateway
- description: SDK for developing mobile applications that connect to Gallagher Command Centre for access control, including code samples and technical guides.
  name: Mobile Connect SDK
- description: Gallagher Bassett API for programmatic integration with third-party claims administration workflows including claim submission, status tracking, and reporting.
  name: Claims Management API
finops:
- has_sources: false
  method: generated
  name: Arthur J. Gallagher Finops
  primary_unit: request
  service_category: API
  slug: arthur-j-gallagher-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arthur-j-gallagher.png
integrations:
- description: Formal partner program for companies integrating with Command Centre, providing access to proprietary technology resources, software licenses, and technical support.
  name: Gallagher Security Technology Partner Program
- description: Third-party administrators and enterprise clients integrate with Gallagher Bassett for outsourced claims management workflows.
  name: Gallagher Bassett Claims Administration
layout: provider
modified: '2026-10-06'
name: Arthur J. Gallagher
nav: Providers
network: true
overview: 'Arthur J. Gallagher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access Groups API, Alarms API, Cardholders API, and 2 more. Tagged areas include Insurance, Brokerage, Risk Management, Claims Management, and Security.


  The Arthur J. Gallagher catalog on APIs.io includes 1 Spectral governance ruleset.


  Arthur J. Gallagher''s developer surface includes engineering blog, developer portal, documentation, and 8 more developer resources.'
plans:
- name: Arthur J. Gallagher Plans Pricing
  plan_count: 3
  slug: arthur-j-gallagher-plans-pricing
press:
- date: ''
  title: 'Arthur J Gallagher''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/arthur-j-gallagher-ai-strategy-analysis-of-dominance-in-insurance-ai/
- date: ''
  title: 'Gallagher AI survey: 82% of respondents report positive ...'
  url: https://investor.ajg.com/news/news-details/2026/Gallagher-AI-survey-82-of-respondents-report-positive-impacts-though-data-protection-errors-remain-top-challenges/default.aspx
- date: ''
  title: Arthur J Gallagher earnings on deck as AI worries meet ...
  url: https://www.investing.com/news/earnings/arthur-j-gallagher-earnings-on-deck-as-ai-worries-meet-revenue-growth-93CH-4650464
- date: ''
  title: Two-thirds of organizations invest in AI training as adoption ...
  url: https://www.prnewswire.com/news-releases/two-thirds-of-organizations-invest-in-ai-training-as-adoption-accelerates---but-governance-gaps-remain-302722954.html
- date: ''
  title: Gallagher launches Blueprint AI risk scoring framework
  url: https://www.stocktitan.net/news/AJG/gallagher-launches-gallagher-blueprint-pairing-ai-and-expert-insight-rikhjs4fhwpo.html
random_paper: 33
rate_limits:
- limit_count: 5
  name: Arthur J. Gallagher Rate Limits
  slug: arthur-j-gallagher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Arthur J. Gallagher API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: arthur-j-gallagher-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/arthur-j-gallagher/arthur-j-gallagher-2026-06-20T172441.png
security:
- kind: domain-security
  name: Arthur J. Gallagher Domain Security
  slug: arthur-j-gallagher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arthur-j-gallagher
tags:
- Insurance
- Brokerage
- Risk Management
- Claims Management
- Security
- Benefits
- Fortune 1000
- Employee Benefits
use_cases:
- description: Technology partners integrate Command Centre REST API to build visitor management systems, CCTV integrations, and security operations center dashboards.
  name: Physical Security Integration
- description: Corporate IT teams integrate access control with HR systems to automatically provision and deprovision employee badge access based on employment status changes.
  name: Access Control Automation
- description: Enterprise clients integrate Gallagher Bassett's claims API with their ERP and HR systems to automate workers compensation and liability claims submission and tracking.
  name: Claims Processing Integration
- description: Security operations teams use the Command Centre API to correlate access events with alarm triggers for automated incident response and reporting.
  name: Incident Response
website: https://www.ajg.com/
---
