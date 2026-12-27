---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: AB Tasty Agentic Access
  operation_count: 4
  slug: ab-tasty-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- description: AB Tastys Remote Control API is a developer and QA tool that lets you programmatically drive the AB Tasty SDK from outside your app or page, so you can precisely control and observe experiments withou
  name: AB Tasty Remote Control API
  slug: ab-tasty-remote-control-api
- description: The AB Tasty Public API provides programmatic access to manage campaigns, monitor and control experiments, manage account users, and integrate AB Tasty with third-party tools. It uses OAuth-style cred
  name: AB Tasty Public API
  slug: ab-tasty-public-api
- baseURL: https://decision.flagship.io/v2
  baseurl_source: spec
  description: The Activate API from AB Tasty — 1 operation(s) for activate.
  name: AB Tasty Activate API
  phrasing_intents:
  - id: postActivate
    intent: Assign a visitor to a variation
    question: How do I manually activate a campaign variation for a visitor?
  phrasing_ops: 1
  slug: ab-tasty-activate-api
- baseURL: https://decision.flagship.io/v2
  baseurl_source: spec
  description: Campaign assignment operations
  name: AB Tasty Campaigns API
  phrasing_intents:
  - id: postEnvironmentidCampaigns
    intent: Get campaign decisions for a visitor
    question: Which experiments and personalizations should this visitor see?
  - id: postEnvironmentidCampaignsCampaignid
    intent: Get one campaign assignment for a visitor
    question: What variation did a specific visitor get in one campaign?
  phrasing_ops: 2
  slug: ab-tasty-campaigns-api
- baseURL: https://decision.flagship.io/v2
  baseurl_source: spec
  description: The Environments API from AB Tasty — 3 operation(s) for environments.
  name: AB Tasty Environments API
  phrasing_intents:
  - id: postEnvironmentidFlags
    intent: Get flag values for a visitor
    question: How do I get the flag values a visitor qualifies for in a given environment?
  phrasing_ops: 1
  slug: ab-tasty-environments-api
artifact_total: 88
collections:
- collection_type: postman
  name: AB Tasty Decision Activate API
  slug: postman-ab-tasty-activate-api
- collection_type: postman
  name: AB Tasty Decision Activate Campaigns API
  slug: postman-ab-tasty-campaigns-api
- collection_type: postman
  name: AB Tasty Decision Activate Environments API
  slug: postman-ab-tasty-environments-api
- collection_type: postman
  name: AB Tasty Decision Activate Flags API
  slug: postman-ab-tasty-flags-api
- collection_type: postman
  name: AB Tasty Decision Activate Post API
  slug: postman-ab-tasty-post-api
- collection_type: open
  name: AB Tasty Decision Activate API
  slug: open-ab-tasty-activate-api
- collection_type: open
  name: AB Tasty Decision Activate Campaigns API
  slug: open-ab-tasty-campaigns-api
- collection_type: open
  name: AB Tasty Decision Activate Environments API
  slug: open-ab-tasty-environments-api
- collection_type: open
  name: AB Tasty Decision Activate Flags API
  slug: open-ab-tasty-flags-api
- collection_type: open
  name: AB Tasty Decision Activate Post API
  slug: open-ab-tasty-post-api
- collection_type: open
  name: AB Tasty Decision API
  slug: open-decision-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://wingify.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/ab-tasty/plans/ab-tasty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ab-tasty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ab-tasty/rate-limits/ab-tasty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ab-tasty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ab-tasty/finops/ab-tasty-finops.yml
  title: ''
  type: FinOps
  url: finops/ab-tasty-finops.yml
- group: other
  href: https://artifacts.apis.io/ab-tasty/capabilities/ab-tasty-capability-edges.yml
  title: AB Tasty Business Capability Map
  type: CapabilityMap
  url: capabilities/ab-tasty-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ab-tasty/overview
- group: agent
  href: https://artifacts.apis.io/ab-tasty/agentic-access/ab-tasty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ab-tasty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ab-tasty/security/ab-tasty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ab-tasty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ab-tasty/authentication/ab-tasty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ab-tasty-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ab-tasty
- group: company
  title: Website
  type: Website
  url: https://www.abtasty.com/
- group: start
  title: Developer Portal
  type: Portal
  url: https://developers.abtasty.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.abtasty.com/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.abtasty.com/pricing/
- group: operate
  title: Support
  type: Support
  url: https://support.abtasty.com/hc/en-us
- group: commercial
  title: Legal Notices
  type: Legal
  url: https://www.abtasty.com/legal-notices/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.abtasty.com/privacy-policy/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/flagship-io
- group: build
  title: AB Tasty CLI
  type: CLI
  url: https://github.com/flagship-io/abtasty-cli
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/flagship-io/mcp-server
- group: design
  title: AB Tasty Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/ab-tasty/refs/heads/main/rules/ab-tasty-spectral-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://www.abtasty.com/feed/
- group: design
  title: AB Tasty Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ab-tasty/refs/heads/main/vocabulary/ab-tasty-vocabulary.yaml
- group: design
  title: Decision API JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/ab-tasty/refs/heads/main/json-ld/ab-tasty-decision-api-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.abtasty.com/llms.txt
created: '2025-06-05'
description: At AB Tasty, we are your partner for pushing great ideas even further through optimization. We achieve this by empowering brands to build better experiences using personalization, experimentation, recommendations, merchandising, and the market's only emotions-based segmentation solution.
examples:
- key_count: 5
  name: Decision Api Activation Request Example
  slug: decision-api-activation-request-example
- key_count: 4
  name: Decision Api Batch Activation Item Example
  slug: decision-api-batch-activation-item-example
- key_count: 2
  name: Decision Api Batch Activation Request Example
  slug: decision-api-batch-activation-request-example
- key_count: 3
  name: Decision Api Campaign Example
  slug: decision-api-campaign-example
- key_count: 6
  name: Decision Api Campaign Request Example
  slug: decision-api-campaign-request-example
- key_count: 4
  name: Decision Api Campaign Response Full Example
  slug: decision-api-campaign-response-full-example
- key_count: 2
  name: Decision Api Campaign Response Normal Example
  slug: decision-api-campaign-response-normal-example
- key_count: 2
  name: Decision Api Campaign Response Simple Example
  slug: decision-api-campaign-response-simple-example
- key_count: 2
  name: Decision Api Campaign Variation Example
  slug: decision-api-campaign-variation-example
- key_count: 1
  name: Decision Api Flag Example
  slug: decision-api-flag-example
- key_count: 9
  name: Decision Api Flag Metadata Example
  slug: decision-api-flag-metadata-example
- key_count: 0
  name: Decision Api Flags Response Example
  slug: decision-api-flags-response-example
- key_count: 0
  name: Decision Api Single Campaign Request Example
  slug: decision-api-single-campaign-request-example
features:
- description: Advanced A/B testing with conversion safety mechanisms and unlimited variations
  name: A/B Testing
- description: Server-side feature flags with targeting and gradual rollouts
  name: Feature Flags
- description: Experience customization based on emotional needs and engagement segmentation
  name: Personalization
- description: Unified search, recommendations, and product visibility control
  name: E-Merchandising
- description: Progressive feature release with automatic KPI-triggered rollbacks
  name: Progressive Rollouts
- description: AI-powered prompt-based visual modifications for experiments
  name: AI Visual Editor
- description: Real-time predictive AI for anonymous visitor personalization targeting 90% of visitors
  name: AdaptiveCX
- description: Test multiple variables simultaneously across web and mobile
  name: Multivariate Testing
finops:
- has_sources: true
  method: derived
  name: AB Tasty Finops
  primary_unit: ''
  service_category: ''
  slug: ab-tasty-finops
  template: true
image: /assets/icons/ab-tasty.png
integrations:
- description: Partnership with Google Cloud for infrastructure and analytics integration
  name: Google Cloud
- description: Connect with analytics platforms via the integration hub for data sharing
  name: Analytics Tools
- description: Customer Data Platform integrations for enhanced visitor profiling
  name: CDPs
- description: OpenFeature provider integration for standardized feature flag management
  name: OpenFeature
- description: Edge function integration with Vercel for server-side experimentation
  name: Vercel
- description: Cloudflare Worker integration for edge-based feature experimentation
  name: Cloudflare
- description: AWS Lambda integration for serverless feature experimentation
  name: AWS Lambda
- description: Fastly worker integration for CDN-level feature experimentation
  name: Fastly
- description: Akamai worker integration for CDN-level feature experimentation
  name: Akamai
- description: Shopify Hydrogen framework integration for headless commerce experimentation
  name: Shopify Hydrogen
json_schemas:
- name: ActivationRequest
  property_count: 5
  slug: decision-api-activation-request
- name: BatchActivationItem
  property_count: 4
  slug: decision-api-batch-activation-item
- name: BatchActivationRequest
  property_count: 2
  slug: decision-api-batch-activation-request
- name: CampaignRequest
  property_count: 6
  slug: decision-api-campaign-request
- name: CampaignResponseFull
  property_count: 4
  slug: decision-api-campaign-response-full
- name: CampaignResponseNormal
  property_count: 2
  slug: decision-api-campaign-response-normal
- name: CampaignResponseSimple
  property_count: 2
  slug: decision-api-campaign-response-simple
- name: Campaign
  property_count: 3
  slug: decision-api-campaign
- name: CampaignVariation
  property_count: 2
  slug: decision-api-campaign-variation
- name: FlagMetadata
  property_count: 9
  slug: decision-api-flag-metadata
- name: Flag
  property_count: 2
  slug: decision-api-flag
- name: FlagsResponse
  property_count: 0
  slug: decision-api-flags-response
- name: SingleCampaignRequest
  property_count: 2
  slug: decision-api-single-campaign-request
json_structures:
- name: Decision Api Activation Request Structure
  property_count: 5
  slug: decision-api-activation-request-structure
- name: Decision Api Batch Activation Item Structure
  property_count: 4
  slug: decision-api-batch-activation-item-structure
- name: Decision Api Batch Activation Request Structure
  property_count: 2
  slug: decision-api-batch-activation-request-structure
- name: Decision Api Campaign Request Structure
  property_count: 6
  slug: decision-api-campaign-request-structure
- name: Decision Api Campaign Response Full Structure
  property_count: 4
  slug: decision-api-campaign-response-full-structure
- name: Decision Api Campaign Response Normal Structure
  property_count: 2
  slug: decision-api-campaign-response-normal-structure
- name: Decision Api Campaign Response Simple Structure
  property_count: 2
  slug: decision-api-campaign-response-simple-structure
- name: Decision Api Campaign Structure
  property_count: 3
  slug: decision-api-campaign-structure
- name: Decision Api Campaign Variation Structure
  property_count: 2
  slug: decision-api-campaign-variation-structure
- name: Decision Api Flag Metadata Structure
  property_count: 9
  slug: decision-api-flag-metadata-structure
- name: Decision Api Flag Structure
  property_count: 2
  slug: decision-api-flag-structure
- name: Decision Api Flags Response Structure
  property_count: 0
  slug: decision-api-flags-response-structure
- name: Decision Api Single Campaign Request Structure
  property_count: 0
  slug: decision-api-single-campaign-request-structure
jsonld:
- class_count: 13
  name: Ab Tasty Decision Api Context
  property_count: 29
  slug: ab-tasty-decision-api-context
layout: provider
modified: '2026-05-19'
name: AB Tasty
nav: Providers
network: true
overview: 'AB Tasty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activate API, Campaigns API, Environments API, and 2 more. Tagged areas include Aggregation, Experimentation, Feature Flags, Personalization, and A/B Testing.


  The AB Tasty catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AB Tasty''s developer surface includes pricing, authentication, developer portal, documentation, support, legal docs, CLI, and 18 more developer resources.'
plans:
- name: AB Tasty Plans Pricing
  plan_count: 3
  slug: ab-tasty-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: AB Tasty Rate Limits
  slug: ab-tasty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AB Tasty — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ab-tasty-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: AB Tasty API Rules
  rule_count: 46
  severity_counts:
    error: 13
    hint: 0
    info: 6
    warn: 27
  slug: ab-tasty-spectral-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.46
  coverage:
    artifact_dirs: 27
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 27.3
    contract_quality: 35.0
    developer_ergonomics: 64.0
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ab-tasty/ab-tasty-2026-06-20T163043.png
security:
- kind: authentication
  name: AB Tasty Authentication
  slug: ab-tasty-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AB Tasty Domain Security
  slug: ab-tasty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ab-tasty
tags:
- Aggregation
- Experimentation
- Feature Flags
- Personalization
- A/B Testing
use_cases:
- description: Run A/B tests and multivariate experiments on websites to optimize conversion rates
  name: Web Experimentation
- description: Multi-channel feature testing across devices via API or SDK implementation
  name: Feature Experimentation
- description: Backend and edge worker experiments using the Decision API
  name: Server-Side Testing
- description: Merchandising, recommendations, and personalized product experiences
  name: E-commerce Optimization
- description: Gradual feature rollouts with automated rollback based on KPI monitoring
  name: Progressive Deployment
- description: AI-driven real-time personalization for anonymous visitors
  name: Anonymous Personalization
website: https://www.abtasty.com/
---
