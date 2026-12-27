---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Charter Communications Agentic Access
  operation_count: 6
  slug: charter-communications-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.charter.com
  baseurl_source: contract
  description: Connected device operations
  name: Charter Communications Devices API
  slug: charter-communications-devices-api
- baseURL: https://api.charter.com
  baseurl_source: contract
  description: Network status operations
  name: Charter Communications Network API
  slug: charter-communications-network-api
- baseURL: https://enterprise.spectrum.com/api
  baseurl_source: declared
  description: Carrier serviceability operations
  name: Charter Communications Serviceability API
  slug: charter-communications-serviceability-api
- baseURL: https://enterprise.spectrum.com/api
  baseurl_source: declared
  description: Service ticket operations
  name: Charter Communications Tickets API
  slug: charter-communications-tickets-api
artifact_total: 19
collections:
- collection_type: open
  name: Charter Communications Bryte IQ API
  slug: open-charter-communications-bryte-iq-api
- collection_type: open
  name: Charter Communications Bryte IQ Devices API
  slug: open-charter-communications-devices-api
- collection_type: open
  name: Charter Communications Bryte IQ Devices Network API
  slug: open-charter-communications-network-api
- collection_type: open
  name: Charter Communications Bryte IQ Devices Serviceability API
  slug: open-charter-communications-serviceability-api
- collection_type: open
  name: Charter Communications Spectrum Enterprise API
  slug: open-charter-communications-spectrum-enterprise-api
- collection_type: open
  name: Charter Communications Bryte IQ Devices Tickets API
  slug: open-charter-communications-tickets-api
common:
- group: commercial
  href: https://artifacts.apis.io/charter-communications/plans/charter-communications-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charter-communications-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charter-communications/rate-limits/charter-communications-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charter-communications-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charter-communications/finops/charter-communications-finops.yml
  title: ''
  type: FinOps
  url: finops/charter-communications-finops.yml
- group: other
  href: https://artifacts.apis.io/charter-communications/capabilities/charter-communications-capability-edges.yml
  title: Charter Communications Business Capability Map
  type: CapabilityMap
  url: capabilities/charter-communications-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/charter-communications/agentic-access/charter-communications-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charter-communications-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charter-communications/security/charter-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charter-communications-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charter-communications
- group: company
  title: ''
  type: Website
  url: https://corporate.charter.com/
- group: other
  title: ''
  type: ConsumerSite
  url: https://www.spectrum.com/
- group: other
  title: ''
  type: EnterpriseSite
  url: https://enterprise.spectrum.com/
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.charter.com/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.charter.com/
- group: company
  title: ''
  type: Careers
  url: https://jobs.spectrum.com/
- group: operate
  title: ''
  type: Support
  url: https://www.spectrum.net/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spectrum.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spectrum.com/policies/your-privacy-rights
- group: design
  href: https://artifacts.apis.io/charter-communications/json-ld/charter-communications-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/charter-communications-context.jsonld
- group: docs
  href: https://artifacts.apis.io/charter-communications/json-schema/charter-communications-ticket-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charter-communications-ticket-schema.json
- group: docs
  href: https://artifacts.apis.io/charter-communications/json-schema/charter-communications-serviceability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charter-communications-serviceability-schema.json
created: '2026-03-21'
description: Charter Communications, Inc. is a leading broadband connectivity company and cable operator serving more than 32 million customers in 41 states through its Spectrum brand. Charter offers internet, TV, mobile, and voice services to residential and business customers, and exposes developer APIs through the Spectrum Enterprise portal for service ticketing and carrier serviceability, and through the Bryte IQ Network-as-a-Service platform built on the Linux Foundation CAMARA project.
finops:
- has_sources: true
  method: generated
  name: Charter Communications Finops
  primary_unit: ''
  service_category: Telecommunications / Broadband
  slug: charter-communications-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charter-communications.png
json_schemas:
- name: Spectrum Enterprise Serviceability
  property_count: 3
  slug: charter-communications-serviceability
- name: Spectrum Enterprise Service Ticket
  property_count: 8
  slug: charter-communications-ticket
jsonld:
- class_count: 0
  name: Charter Communications Context
  property_count: 4
  slug: charter-communications-context
layout: provider
modified: '2026-05-19'
name: Charter Communications
nav: Providers
network: true
overview: 'Charter Communications publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Devices API, Network API, Serviceability API, and 1 more. Tagged areas include Broadband, Cable, CAMARA, Enterprise, and Network as a Service.


  The Charter Communications catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Charter Communications'' developer surface includes support and 18 more developer resources.'
plans:
- name: Charter Communications Plans Pricing
  plan_count: 2
  slug: charter-communications-plans-pricing
press:
- date: ''
  title: SPECTRUM BUSINESS AND RINGCENTRAL EXPAND ...
  url: https://www.prnewswire.com/news-releases/spectrum-business-and-ringcentral-expand-partnership-with-ai-contact-center-and-conversation-intelligence-to-transform-customer-experiences-302711074.html
- date: ''
  title: Charter Announces Strategic Collaboration With AWS
  url: https://corporate.charter.com/newsroom/charter-strategic-collaboration-with-amazon-web-services
- date: ''
  title: Charter Communications Launches Spectrum Voice ID ...
  url: https://corporate.charter.com/newsroom/charter-communications-launches-spectrum-voice-id-accelerates-ai-use-to-enhance-customer-experience
- date: ''
  title: Spectrum Reach Introduces AI Ad Platform with Waymark
  url: https://corporate.charter.com/newsroom/spectrum-reach-introduces-ai-ad-platform-with-waymark
- date: ''
  title: 'AI Inside: Artificial Intelligence for Network and Customer ...'
  url: https://techexpo.scte.org/session/ai-inside-artificial-intelligence-for-network-and-customer-experience-innovation/
random_paper: 23
rate_limits:
- limit_count: 2
  name: Charter Communications Rate Limits
  slug: charter-communications-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Charter Communications — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: charter-communications-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 20.4
      score: 9.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.85
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 52.7
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/charter-communications/charter-communications-2026-06-20T174233.png
security:
- kind: domain-security
  name: Charter Communications Domain Security
  slug: charter-communications-domain-security
  summary_line: TLSv1.3 · DMARC
slug: charter-communications
tags:
- Broadband
- Cable
- CAMARA
- Enterprise
- Network as a Service
- NaaS
- Spectrum
- Telecommunications
- Ticketing
- Fortune 500
website: https://corporate.charter.com/
---
