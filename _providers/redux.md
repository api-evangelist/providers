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
  score: 13.0
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: 'Core Redux library for managing application state through a predictable unidirectional data flow. The library exposes createStore, combineReducers, applyMiddleware, compose, and bindActionCreators as '
  name: Redux Core API
  slug: redux-core-api
- description: Official React bindings for Redux, enabling React components to interact with a Redux store. Provides hooks (useSelector, useDispatch, useStore) and a Provider component for connecting the Redux store
  name: React Redux API
  slug: react-redux-api
- description: The official, opinionated, batteries-included toolset for efficient Redux development. Redux Toolkit simplifies common Redux use cases including store setup, creating reducers and writing immutable up
  name: Redux Toolkit API
  slug: redux-toolkit-api
- description: Developer tools for debugging Redux applications with time-travel debugging capabilities. The Redux DevTools Extension allows inspection of every state and action payload dispatched, going back in tim
  name: Redux DevTools API
  slug: redux-devtools-api
- description: A Redux middleware library that aims to make application side effects such as asynchronous data fetching and accessing browser caches easier to manage and more efficient to execute. Uses ES6 Generator
  name: Redux Saga
  slug: redux-saga
- description: RxJS-based middleware for Redux. Compose and cancel async actions to create side effects and more using Epics. An epic is a function which takes a stream of actions and returns a stream of actions.
  name: Redux Observable
  slug: redux-observable
- description: Thunk middleware for Redux, included by default with Redux Toolkit. Allows writing action creators that return a function instead of an action object, enabling delayed dispatch and conditional dispatc
  name: Redux Thunk
  slug: redux-thunk
- description: A selector library for Redux. Selectors are functions that compute derived data from the Redux state, allowing Redux to store the minimal possible state. Reselect creates memoized selector functions t
  name: Reselect
  slug: reselect
- description: Redux API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Redux API
  slug: redux-api
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/redux/rules/redux-rules.yml
  title: ''
  type: Spectral
  url: rules/redux-rules.yml
- group: design
  href: https://artifacts.apis.io/redux/rules/redux-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/redux-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/redux/json-ld/redux-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redux-context.jsonld
- group: design
  href: https://artifacts.apis.io/redux/data-model/redux-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redux-data-model.yml
- group: design
  href: https://artifacts.apis.io/redux/conformance/redux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redux-conformance.yml
- group: other
  href: https://artifacts.apis.io/redux/hosts/redux-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redux-hosts.yml
- group: build
  href: https://artifacts.apis.io/redux/integrations/redux-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/redux-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/redux/vendors/redux-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redux-vendors.yml
- group: build
  href: https://artifacts.apis.io/redux/packages/redux-packages.yml
  title: ''
  type: SDKs
  url: packages/redux-packages.yml
- group: build
  href: https://artifacts.apis.io/redux/packages/redux-packages.yml
  title: ''
  type: Packages
  url: packages/redux-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://redux.js.org/toolkit/api/configureStore
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.js.org/
- group: commercial
  href: https://artifacts.apis.io/redux/plans/redux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redux-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/redux/rate-limits/redux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redux-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redux/finops/redux-finops.yml
  title: ''
  type: FinOps
  url: finops/redux-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/reduxjs/redux/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/reduxjs/redux/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/reduxjs/redux/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/redux/security/redux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redux.js.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reduxjs
- group: company
  title: ''
  type: Blog
  url: https://blog.isquaredsoftware.com/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/redux
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/reduxjs
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/redux
- group: docs
  title: ''
  type: StyleGuide
  url: https://redux.js.org/style-guide/style-guide
- group: operate
  title: ''
  type: FAQ
  url: https://redux.js.org/faq
- group: learn
  title: ''
  type: Tutorials
  url: https://redux.js.org/tutorials/essentials/part-1-overview-concepts
- group: commercial
  title: ''
  type: License
  url: https://github.com/reduxjs/redux/blob/master/LICENSE.md
- group: docs
  href: https://artifacts.apis.io/redux/json-schema/redux-store-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/redux-store-schema.json
- group: docs
  href: https://artifacts.apis.io/redux/json-schema/redux-action-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/redux-action-schema.json
- group: design
  href: https://artifacts.apis.io/redux/json-structure/redux-store-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/redux-store-structure.json
- group: design
  href: https://artifacts.apis.io/redux/json-ld/redux-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/redux-context.jsonld
- group: design
  href: https://artifacts.apis.io/redux/vocabulary/redux-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redux-vocabulary.yml
coverage:
  checked: '2026-12-23'
  detail: Documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://redux.js.org/api/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-15'
description: Redux is a predictable state container for JavaScript apps. It helps write applications that behave consistently, run in different environments (client, server, and native), and are easy to test. Redux provides a single immutable state tree, pure reducer functions for state transitions, and a unidirectional data flow pattern based on the Flux architecture. The Redux ecosystem includes React Redux for React bindings, Redux Toolkit for simplified development patterns, and Redux DevTools for time-travel debugging. Redux is widely used with React but can be paired with any JavaScript view library.
finops:
- has_sources: false
  method: generated
  name: Redux Finops
  primary_unit: request
  service_category: API
  slug: redux-finops
  template: true
image: https://redux.js.org/img/redux-logo-landscape.png
json_schemas:
- name: Redux Action
  property_count: 4
  slug: redux-action
- name: PatchPostsPostidRequest
  property_count: 1
  slug: redux-patch-posts-postid-request
- name: Redux Store
  property_count: 4
  slug: redux-store
json_structures:
- name: Redux Store Structure
  property_count: 0
  slug: redux-store-structure
jsonld:
- class_count: 9
  name: Redux Context
  property_count: 11
  slug: redux-context
layout: provider
modified: '2026-05-02'
name: Redux
nav: Providers
network: true
overview: 'Redux is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Flux Architecture, Frontend, JavaScript, Predictable State, and React.


  The Redux catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Redux''s developer surface includes getting-started guide, documentation, engineering blog, Stack Overflow tag, FAQ, and 29 more developer resources.'
plans:
- name: Redux Plans Pricing
  plan_count: 3
  slug: redux-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Redux Rate Limits
  slug: redux-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Redux — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: redux-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Redux API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: redux-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: base
      contribution: 3.61
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 28.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.4
    catalog_earned_first_party: 0.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 22.9
    developer_ergonomics: 41.9
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 25.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redux/redux-2026-06-20T192739.png
security:
- kind: domain-security
  name: Redux Domain Security
  slug: redux-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: redux
tags:
- Flux Architecture
- Frontend
- JavaScript
- Predictable State
- React
- State Management
- TypeScript
website: https://redux.js.org
---
