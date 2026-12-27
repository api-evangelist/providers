---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 2
  name: Sentinel Hub Agentic Access
  operation_count: 95
  slug: sentinel-hub-agentic-access
  summary_line: 95 operations · 34 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: OGC-standard web services (WMS, WCS, WFS, WMTS) for integrating Sentinel Hub satellite imagery into GIS applications such as QGIS, ArcGIS, OpenLayers, and Google Earth. Authentication uses a configura
  name: Sentinel Hub OGC Services
  slug: ogc
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: '**NOTE:** _Asynchronous Processing API is currently in beta release._'
  name: Sentinel Hub Async Process API
  slug: sentinel-hub-async-process-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The batch_statistical API from Sentinel Hub — 6 operation(s) for batch_statistical.
  name: Sentinel Hub Batch Statistical API
  slug: sentinel-hub-batch-statistical-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The batch_v2_process API from Sentinel Hub — 5 operation(s) for batch_v2_process.
  name: Sentinel Hub Batch V2 Process API
  slug: sentinel-hub-batch-v2-process-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The batch_v2_tiling_grid API from Sentinel Hub — 2 operation(s) for batch_v2_tiling_grid.
  name: Sentinel Hub Batch V2 Tiling Grid API
  slug: sentinel-hub-batch-v2-tiling-grid-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The byoc_collection API from Sentinel Hub — 3 operation(s) for byoc_collection.
  name: Sentinel Hub Byoc Collection API
  slug: sentinel-hub-byoc-collection-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The byoc_tile API from Sentinel Hub — 5 operation(s) for byoc_tile.
  name: Sentinel Hub Byoc Tile API
  slug: sentinel-hub-byoc-tile-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  conformant_ops: 0
  description: This is an OpenAPI definition of the SpatioTemporal Asset Catalog API - Collections specification. This is a subset of the STAC API - Features specification.
  name: Sentinel Hub Catalog Collections API
  slug: sentinel-hub-catalog-collections-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  conformant_ops: 0
  description: This is an OpenAPI definition of the SpatioTemporal Asset Catalog API - Core specification. Any service that implements this endpoint to allow discovery of spatiotemporal assets can be considered a ST
  name: Sentinel Hub Catalog Core API
  slug: sentinel-hub-catalog-core-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: 'This is an OpenAPI definition of the SpatioTemporal Asset Catalog API - Features specification. This extends OGC API - Features - Part 1: Core.'
  name: Sentinel Hub Catalog Features API
  slug: sentinel-hub-catalog-features-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: This is an OpenAPI definition of the SpatioTemporal Asset Catalog API - Item Search specification.
  name: Sentinel Hub Catalog Item Search API
  slug: sentinel-hub-catalog-item-search-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use [Planet Orders API](https://docs.planet.com/develop/apis/orders/reference/) instead.
  name: Sentinel Hub Dataimport Delivery API
  slug: sentinel-hub-dataimport-delivery-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use [Planet Orders API](https://docs.planet.com/develop/apis/orders/reference/) instead.
  name: Sentinel Hub Dataimport Order API
  slug: sentinel-hub-dataimport-order-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use [Planet Data API](https://docs.planet.com/develop/apis/data/reference/) instead.
  name: Sentinel Hub Dataimport Product API
  slug: sentinel-hub-dataimport-product-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The dataimport_quota API from Sentinel Hub — 2 operation(s) for dataimport_quota.
  name: Sentinel Hub Dataimport Quota API
  slug: sentinel-hub-dataimport-quota-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use [Planet Item Search](https://docs.planet.com/develop/apis/data/reference/#tag/Item-Search) instead.
  name: Sentinel Hub Dataimport Search API
  slug: sentinel-hub-dataimport-search-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use [Planet Subscriptions API](https://docs.planet.com/develop/apis/subscriptions/reference/) instead.
  name: Sentinel Hub Dataimport Subscription API
  slug: sentinel-hub-dataimport-subscription-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use [Planet Subscriptions API](https://docs.planet.com/develop/apis/subscriptions/reference/) instead.
  name: Sentinel Hub Dataimport Subscription Delivery API
  slug: sentinel-hub-dataimport-subscription-delivery-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use the [BYOC API](https://docs.planet.com/develop/apis/byoc/reference/#tag/byoc_tile) instead to work with
  name: Sentinel Hub Dataimport Subscription Tile Delivery API
  slug: sentinel-hub-dataimport-subscription-tile-delivery-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: TPDI Service for Planet data is deprecated and will be sunset on November 11th, 2026. Please use the [BYOC API](https://docs.planet.com/develop/apis/byoc/reference/#tag/byoc_tile) instead to work with
  name: Sentinel Hub Dataimport Tile Delivery API
  slug: sentinel-hub-dataimport-tile-delivery-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The metadata_collection API from Sentinel Hub — 3 operation(s) for metadata_collection.
  name: Sentinel Hub Metadata Collection API
  slug: sentinel-hub-metadata-collection-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The metadata_location API from Sentinel Hub — 2 operation(s) for metadata_location.
  name: Sentinel Hub Metadata Location API
  slug: sentinel-hub-metadata-location-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: Make sure to use the appropriate <a href="https://docs.sentinel-hub.com/api/latest/data/" target="_blank">end-point for each of the datasets</a>, e.g. for Landsat, Sentinel-3, etc.
  name: Sentinel Hub Process API
  slug: sentinel-hub-process-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The statistical API from Sentinel Hub — 1 operation(s) for statistical.
  name: Sentinel Hub Statistical API
  slug: sentinel-hub-statistical-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The zarr_array API from Sentinel Hub — 2 operation(s) for zarr_array.
  name: Sentinel Hub Zarr Array API
  slug: sentinel-hub-zarr-array-api
- baseURL: https://services.sentinel-hub.com
  baseurl_source: declared
  description: The zarr_collection API from Sentinel Hub — 3 operation(s) for zarr_collection.
  name: Sentinel Hub Zarr Collection API
  slug: sentinel-hub-zarr-collection-api
artifact_total: 342
collections:
- collection_type: open
  name: API Reference async_process API
  slug: open-sentinel-hub-async-process-api
- collection_type: open
  name: API Reference async_process batch_statistical API
  slug: open-sentinel-hub-batch-statistical-api
- collection_type: open
  name: API Reference async_process batch_v2_process API
  slug: open-sentinel-hub-batch-v2-process-api
- collection_type: open
  name: API Reference async_process batch_v2_tiling_grid API
  slug: open-sentinel-hub-batch-v2-tiling-grid-api
- collection_type: open
  name: API Reference async_process byoc_collection API
  slug: open-sentinel-hub-byoc-collection-api
- collection_type: open
  name: API Reference async_process byoc_tile API
  slug: open-sentinel-hub-byoc-tile-api
- collection_type: open
  name: API Reference async_process catalog_collections API
  slug: open-sentinel-hub-catalog-collections-api
- collection_type: open
  name: API Reference async_process catalog_core API
  slug: open-sentinel-hub-catalog-core-api
- collection_type: open
  name: API Reference async_process catalog_features API
  slug: open-sentinel-hub-catalog-features-api
- collection_type: open
  name: API Reference async_process catalog_item_search API
  slug: open-sentinel-hub-catalog-item-search-api
- collection_type: open
  name: API Reference async_process dataimport_delivery API
  slug: open-sentinel-hub-dataimport-delivery-api
- collection_type: open
  name: API Reference async_process dataimport_order API
  slug: open-sentinel-hub-dataimport-order-api
- collection_type: open
  name: API Reference async_process dataimport_product API
  slug: open-sentinel-hub-dataimport-product-api
- collection_type: open
  name: API Reference async_process dataimport_quota API
  slug: open-sentinel-hub-dataimport-quota-api
- collection_type: open
  name: API Reference async_process dataimport_search API
  slug: open-sentinel-hub-dataimport-search-api
- collection_type: open
  name: API Reference async_process dataimport_subscription API
  slug: open-sentinel-hub-dataimport-subscription-api
- collection_type: open
  name: API Reference async_process dataimport_subscription_delivery API
  slug: open-sentinel-hub-dataimport-subscription-delivery-api
- collection_type: open
  name: API Reference async_process dataimport_subscription_tile_delivery API
  slug: open-sentinel-hub-dataimport-subscription-tile-delivery-api
- collection_type: open
  name: API Reference async_process dataimport_tile_delivery API
  slug: open-sentinel-hub-dataimport-tile-delivery-api
- collection_type: open
  name: API Reference async_process metadata_collection API
  slug: open-sentinel-hub-metadata-collection-api
- collection_type: open
  name: API Reference async_process metadata_location API
  slug: open-sentinel-hub-metadata-location-api
- collection_type: open
  name: API Reference async_process process API
  slug: open-sentinel-hub-process-api
- collection_type: open
  name: API Reference async_process statistical API
  slug: open-sentinel-hub-statistical-api
- collection_type: open
  name: API Reference async_process zarr_array API
  slug: open-sentinel-hub-zarr-array-api
- collection_type: open
  name: API Reference async_process zarr_collection API
  slug: open-sentinel-hub-zarr-collection-api
common:
- group: agent
  href: https://artifacts.apis.io/sentinel-hub/agentic-access/sentinel-hub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentinel-hub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sentinel-hub/security/sentinel-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentinel-hub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sentinel-hub/authentication/sentinel-hub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentinel-hub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sentinel-hub/scopes/sentinel-hub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sentinel-hub-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentinel-hub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sentinel-hub.com/api/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sentinel-hub.com/api/latest/reference/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.sentinel-hub.com/api/latest/api/overview/authentication/
- group: commercial
  title: ''
  type: Billing
  url: https://docs.sentinel-hub.com/api/latest/api/overview/billing/
- group: operate
  title: ''
  type: RateLimiting
  url: https://docs.sentinel-hub.com/api/latest/api/overview/rate-limiting/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sentinel-hub
- group: operate
  title: ''
  type: Forums
  url: https://forum.sentinel-hub.com/
- group: other
  title: ''
  type: Dashboard
  url: https://apps.sentinel-hub.com/dashboard/
- group: commercial
  href: https://artifacts.apis.io/sentinel-hub/plans/sentinel-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentinel-hub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sentinel-hub/rate-limits/sentinel-hub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sentinel-hub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sentinel-hub/finops/sentinel-hub-finops.yml
  title: ''
  type: FinOps
  url: finops/sentinel-hub-finops.yml
created: '2026-06-13'
description: Sentinel Hub by Sinergise is a cloud-based satellite imagery processing platform providing REST APIs for accessing, processing, and analysing data from Sentinel, Landsat, MODIS, and commercial satellite constellations. APIs deliver raw imagery, rendered images, and geospatial statistics on demand using custom EvalScript processing without requiring data downloads.
examples:
- key_count: 6
  name: Getcatalogitemsearch  Resp 200  Response_200
  slug: getCatalogItemSearch--resp-200--response_200
- key_count: 5
  name: Postcatalogitemsearch  Default
  slug: postCatalogItemSearch--default
- key_count: 6
  name: Postcatalogitemsearch  Resp 200  Response_200
  slug: postCatalogItemSearch--resp-200--response_200
finops:
- has_sources: true
  method: generated
  name: Sentinel Hub Finops
  primary_unit: ''
  service_category: Geospatial and Earth Observation
  slug: sentinel-hub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sentinel-hub.png
json_schemas:
- name: Aggregation
  property_count: 2
  slug: Aggregation
- name: AnalysisReadyPlanetScopeDataSpec
  property_count: 3
  slug: AnalysisReadyPlanetScopeDataSpec
- name: ArrayOverride
  property_count: 1
  slug: ArrayOverride
- name: ArrayOverrides
  property_count: 0
  slug: ArrayOverrides
- name: ArrayParameters
  property_count: 5
  slug: ArrayParameters
- name: AsyncProcessGSBucketInfoTemplated
  property_count: 2
  slug: AsyncProcessGSBucketInfoTemplated
- name: AsyncProcessOutputDelivery
  property_count: 1
  slug: AsyncProcessOutputDelivery
- name: AsyncProcessOutputDeliveryV2
  property_count: 0
  slug: AsyncProcessOutputDeliveryV2
- name: AsyncProcessRequest
  property_count: 4
  slug: AsyncProcessRequest
- name: AsyncProcessRequestOutput
  property_count: 6
  slug: AsyncProcessRequestOutput
- name: AsyncProcessS3BucketInfoTemplated
  property_count: 5
  slug: AsyncProcessS3BucketInfoTemplated
- name: AsyncStatusResponse
  property_count: 2
  slug: AsyncStatusResponse
- name: BYOCCollection
  property_count: 9
  slug: BYOCCollection
- name: BYOCCollectionAdditionalData
  property_count: 6
  slug: BYOCCollectionAdditionalData
- name: BYOCCollectionMetadata
  property_count: 5
  slug: BYOCCollectionMetadata
- name: BYOCCollectionResponse
  property_count: 1
  slug: BYOCCollectionResponse
- name: BYOCCollectionUpdatePayload
  property_count: 4
  slug: BYOCCollectionUpdatePayload
- name: BYOCCollectionsResponse
  property_count: 2
  slug: BYOCCollectionsResponse
- name: BYOC / BATCH / ZARR
  property_count: 3
  slug: BYOCDataset
- name: BYOCFiltering
  property_count: 2
  slug: BYOCFiltering
- name: BYOCFormat
  property_count: 6
  slug: BYOCFormat
- name: BYOCTile
  property_count: 8
  slug: BYOCTile
- name: BYOCTileAdditionalData
  property_count: 2
  slug: BYOCTileAdditionalData
- name: BYOCTileResponse
  property_count: 1
  slug: BYOCTileResponse
- name: BYOCTileStatus
  property_count: 0
  slug: BYOCTileStatus
- name: BYOCTileUpdatePayload
  property_count: 2
  slug: BYOCTileUpdatePayload
- name: BYOCTilesResponse
  property_count: 2
  slug: BYOCTilesResponse
- name: BandMetadata
  property_count: 2
  slug: BandMetadata
- name: BandStatistics
  property_count: 2
  slug: BandStatistics
- name: BaseDataset
  property_count: 2
  slug: BaseDataset
- name: BaseDatasetProcessing
  property_count: 2
  slug: BaseDatasetProcessing
- name: BatchCogParameters
  property_count: 6
  slug: BatchCogParameters
- name: BatchCollectionMetadata
  property_count: 5
  slug: BatchCollectionMetadata
- name: BatchProcessOutput
  property_count: 7
  slug: BatchProcessOutput
- name: BatchProcessRequest
  property_count: 19
  slug: BatchProcessRequest
- name: BatchStatisticalInput
  property_count: 2
  slug: BatchStatisticalInput
- name: BatchStatisticalRequest
  property_count: 4
  slug: BatchStatisticalRequest
- name: BatchStatisticalRequestAggregation
  property_count: 2
  slug: BatchStatisticalRequestAggregation
- name: BatchStatisticsTaskDto
  property_count: 6
  slug: BatchStatisticsTaskDto
- name: BatchStatisticsTaskStatusDto
  property_count: 8
  slug: BatchStatisticsTaskStatusDto
- name: BatchTileOrigin
  property_count: 3
  slug: BatchTileOrigin
- name: BatchV2ArrayOverride
  property_count: 1
  slug: BatchV2ArrayOverride
- name: BatchV2CogParameters
  property_count: 6
  slug: BatchV2CogParameters
- name: GeoPackageFeatureDefaults
  property_count: 3
  slug: BatchV2GeoPackageFeatureDefaults
- name: GeoPackageInput
  property_count: 3
  slug: BatchV2GeoPackageInput
- name: BatchV2ProcessInput
  property_count: 0
  slug: BatchV2ProcessInput
- name: BatchV2ProcessOutput
  property_count: 0
  slug: BatchV2ProcessOutput
- name: BatchV2ProcessRequest
  property_count: 4
  slug: BatchV2ProcessRequest
- name: BatchV2ProcessRequestUpdatePayload
  property_count: 1
  slug: BatchV2ProcessRequestUpdatePayload
- name: BatchV2ProcessTask
  property_count: 14
  slug: BatchV2ProcessTask
- name: RasterOutput
  property_count: 8
  slug: BatchV2RasterOutput
- name: BatchV2TilingGridDescriptor
  property_count: 3
  slug: BatchV2TilingGridDescriptor
- name: BatchV2TilingGridDescriptorProperties
  property_count: 4
  slug: BatchV2TilingGridDescriptorProperties
- name: TilingGridInput
  property_count: 5
  slug: BatchV2TilingGridInput
- name: ZarrOutput
  property_count: 5
  slug: BatchV2ZarrOutput
- name: BatchV2ZarrOutputArrayOverrides
  property_count: 0
  slug: BatchV2ZarrOutputArrayOverrides
- name: BatchV2ZarrOutputArrayParameters
  property_count: 5
  slug: BatchV2ZarrOutputArrayParameters
- name: BatchV2ZarrOutputGroup
  property_count: 3
  slug: BatchV2ZarrOutputGroup
- name: BatchZarrParameters
  property_count: 4
  slug: BatchZarrParameters
- name: Boom
  property_count: 5
  slug: Boom
- name: CalculationDefinition
  property_count: 2
  slug: CalculationDefinition
- name: assets
  property_count: 0
  slug: CatalogAssets
- name: bbox
  property_count: 0
  slug: CatalogBbox
- name: catalog
  property_count: 7
  slug: CatalogCatalog
- name: collection
  property_count: 12
  slug: CatalogCollection
- name: collections
  property_count: 2
  slug: CatalogCollectionsCollections
- name: conformanceClasses
  property_count: 1
  slug: CatalogConformanceClasses
- name: CatalogCoreLandingPage
  property_count: 0
  slug: CatalogCoreLandingPage
- name: datetime
  property_count: 0
  slug: CatalogDatetime
- name: exception
  property_count: 2
  slug: CatalogException
- name: extent
  property_count: 2
  slug: CatalogExtent
- name: featureCollectionGeoJSON
  property_count: 2
  slug: CatalogFeatureCollectionGeoJSON
- name: featureGeoJSON
  property_count: 3
  slug: CatalogFeatureGeoJSON
- name: featureCollectionGeoJSON
  property_count: 4
  slug: CatalogFeaturesFeatureCollectionGeoJSON
- name: numberReturned
  property_count: 0
  slug: CatalogFeaturesNumberReturned
- name: timeStamp
  property_count: 0
  slug: CatalogFeaturesTimeStamp
- name: geometryGeoJSON
  property_count: 0
  slug: CatalogGeometryGeoJSON
- name: geometrycollectionGeoJSON
  property_count: 2
  slug: CatalogGeometrycollectionGeoJSON
- name: item
  property_count: 9
  slug: CatalogItem
- name: itemId
  property_count: 0
  slug: CatalogItemId
- name: bboxFilter
  property_count: 1
  slug: CatalogItemSearchBboxFilter
- name: collectionsArray
  property_count: 0
  slug: CatalogItemSearchCollectionsArray
- name: collectionsFilter
  property_count: 1
  slug: CatalogItemSearchCollectionsFilter
- name: itemCollection
  property_count: 1
  slug: CatalogItemSearchContextItemCollection
- name: datetimeFilter
  property_count: 1
  slug: CatalogItemSearchDatetimeFilter
- name: datetimeInterval
  property_count: 0
  slug: CatalogItemSearchDatetimeInterval
- name: distinct
  property_count: 0
  slug: CatalogItemSearchDistinctDistinct
- name: searchBody
  property_count: 1
  slug: CatalogItemSearchDistinctSearchBody
- name: fields
  property_count: 2
  slug: CatalogItemSearchFieldsFields
- name: searchBody
  property_count: 1
  slug: CatalogItemSearchFieldsSearchBody
- name: filter-cql2-json
  property_count: 0
  slug: CatalogItemSearchFilterFilterCql2Json
- name: filter-cql2-text
  property_count: 0
  slug: CatalogItemSearchFilterFilterCql2Text
- name: filter-crs
  property_count: 0
  slug: CatalogItemSearchFilterFilterCrs
- name: filter-lang
  property_count: 0
  slug: CatalogItemSearchFilterFilterLang
- name: searchBody
  property_count: 3
  slug: CatalogItemSearchFilterSearchBody
- name: ids
  property_count: 0
  slug: CatalogItemSearchIds
- name: idsFilter
  property_count: 1
  slug: CatalogItemSearchIdsFilter
- name: intersectsFilter
  property_count: 1
  slug: CatalogItemSearchIntersectsFilter
- name: itemCollection
  property_count: 3
  slug: CatalogItemSearchItemCollectionItemCollection
- name: limit
  property_count: 0
  slug: CatalogItemSearchLimit
- name: limitFilter
  property_count: 1
  slug: CatalogItemSearchLimitFilter
- name: searchBody
  property_count: 0
  slug: CatalogItemSearchSearchBody
- name: itemType
  property_count: 0
  slug: CatalogItemType
- name: license
  property_count: 0
  slug: CatalogLicense
- name: linestringGeoJSON
  property_count: 2
  slug: CatalogLinestringGeoJSON
- name: Link
  property_count: 8
  slug: CatalogLink
- name: links
  property_count: 0
  slug: CatalogLinks
- name: multilinestringGeoJSON
  property_count: 2
  slug: CatalogMultilinestringGeoJSON
- name: multipointGeoJSON
  property_count: 2
  slug: CatalogMultipointGeoJSON
- name: multipolygonGeoJSON
  property_count: 2
  slug: CatalogMultipolygonGeoJSON
- name: pointGeoJSON
  property_count: 2
  slug: CatalogPointGeoJSON
- name: polygonGeoJSON
  property_count: 2
  slug: CatalogPolygonGeoJSON
- name: properties
  property_count: 1
  slug: CatalogProperties
- name: providers
  property_count: 0
  slug: CatalogProviders
- name: STAC extensions
  property_count: 0
  slug: CatalogStacExtensions
- name: STAC version
  property_count: 0
  slug: CatalogStacVersion
- name: andExpression
  property_count: 2
  slug: Cql2AndExpression
- name: binaryComparisonPredicate
  property_count: 2
  slug: Cql2BinaryComparisonPredicate
- name: booleanExpression
  property_count: 0
  slug: Cql2BooleanExpression
- name: characterExpression
  property_count: 0
  slug: Cql2CharacterExpression
- name: comparisonPredicate
  property_count: 0
  slug: Cql2ComparisonPredicate
- name: isBetweenOperands
  property_count: 0
  slug: Cql2IsBetweenOperands
- name: isBetweenPredicate
  property_count: 2
  slug: Cql2IsBetweenPredicate
- name: cql2NotExpression
  property_count: 2
  slug: Cql2NotExpression
- name: numericExpression
  property_count: 0
  slug: Cql2NumericExpression
- name: propertyRef
  property_count: 1
  slug: Cql2PropertyRef
- name: scalarExpression
  property_count: 0
  slug: Cql2ScalarExpression
- name: scalarOperands
  property_count: 0
  slug: Cql2ScalarOperands
- name: CustomDatasetType
  property_count: 0
  slug: CustomDatasetType
- name: dem
  property_count: 3
  slug: DEMDataset
- name: DEMFiltering
  property_count: 1
  slug: DEMFiltering
- name: DEMProcessing
  property_count: 2
  slug: DEMProcessing
- name: DatasetType
  property_count: 0
  slug: DatasetType
- name: DateTimeInterval
  property_count: 2
  slug: DateTimeInterval
- name: DeliveryArchive
  property_count: 5
  slug: DeliveryArchive
- name: DeliveryArchiveFormat
  property_count: 0
  slug: DeliveryArchiveFormat
- name: DeliveryArchiveStatus
  property_count: 0
  slug: DeliveryArchiveStatus
- name: DeliveryStatus
  property_count: 0
  slug: DeliveryStatus
- name: DeliveryTile
  property_count: 3
  slug: DeliveryTile
- name: GSBucketInfo
  property_count: 2
  slug: GSBucketInfo
- name: GSBucketInfoTemplated
  property_count: 2
  slug: GSBucketInfoTemplated
- name: Geometry
  property_count: 0
  slug: Geometry
- name: Group
  property_count: 3
  slug: Group
- name: hls
  property_count: 3
  slug: HLSDataset
- name: HLSFiltering
  property_count: 4
  slug: HLSFiltering
- name: HistogramDefinition
  property_count: 5
  slug: HistogramDefinition
- name: Interpolator
  property_count: 0
  slug: Interpolator
- name: landsat-ot-l1
  property_count: 2
  slug: L8L1Dataset
- name: landsat-ot-l2
  property_count: 2
  slug: L8L2Dataset
- name: landsat-etm-l1
  property_count: 2
  slug: LETML1Dataset
- name: landsat-etm-l2
  property_count: 2
  slug: LETML2Dataset
- name: landsat-mss-l1
  property_count: 2
  slug: LMSSL1Dataset
- name: landsat-tm-l1
  property_count: 2
  slug: LTML1Dataset
- name: landsat-tm-l2
  property_count: 2
  slug: LTML2Dataset
- name: LandsatDataset
  property_count: 2
  slug: LandsatDataset
- name: LandsatFiltering
  property_count: 3
  slug: LandsatFiltering
- name: LandsatTierFilteringWithRt
  property_count: 1
  slug: LandsatTierFilteringWithRt
- name: LandsatTierFilteringWithoutRt
  property_count: 1
  slug: LandsatTierFilteringWithoutRt
- name: Location
  property_count: 6
  slug: Location
- name: landsat-8-l1c
  property_count: 2
  slug: Ls8Dataset
- name: MaxCloudCoverage
  property_count: 0
  slug: MaxCloudCoverage
- name: MaxarDeliveryProvider
  property_count: 1
  slug: MaxarDeliveryProvider
- name: MaxarMaxOffNadir
  property_count: 0
  slug: MaxarMaxOffNadir
- name: MaxarMaxSunElevation
  property_count: 0
  slug: MaxarMaxSunElevation
- name: MaxarMinOffNadir
  property_count: 0
  slug: MaxarMinOffNadir
- name: MaxarMinSunElevation
  property_count: 0
  slug: MaxarMinSunElevation
- name: MaxarNativeSearchQuery
  property_count: 0
  slug: MaxarNativeSearchQuery
- name: MaxarOrderRequest
  property_count: 1
  slug: MaxarOrderRequest
- name: MaxarRequestBase
  property_count: 1
  slug: MaxarRequestBase
- name: MaxarSearchQuery
  property_count: 1
  slug: MaxarSearchQuery
- name: MaxarSearchResults
  property_count: 1
  slug: MaxarSearchResults
- name: MaxarSensor
  property_count: 0
  slug: MaxarSensor
- name: modis
  property_count: 3
  slug: ModisDataset
- name: ModisFiltering
  property_count: 2
  slug: ModisFiltering
- name: MultiPartBatchRequest
  property_count: 2
  slug: MultiPartBatchRequest
- name: MultiPartBatchV2Request
  property_count: 2
  slug: MultiPartBatchV2Request
- name: MultiPartProcessRequest
  property_count: 2
  slug: MultiPartProcessRequest
- name: MultiPartStatisticalRequest
  property_count: 2
  slug: MultiPartStatisticalRequest
- name: MultiPolygon
  property_count: 2
  slug: MultiPolygon
- name: NativeSearchQuery
  property_count: 0
  slug: NativeSearchQuery
- name: ObjectStorageInfo
  property_count: 1
  slug: ObjectStorageInfo
- name: ObjectStorageInfoV2
  property_count: 0
  slug: ObjectStorageInfoV2
- name: ObjectStorageOutputInfo
  property_count: 1
  slug: ObjectStorageOutputInfo
- name: ObjectStorageOutputInfoV2
  property_count: 0
  slug: ObjectStorageOutputInfoV2
- name: Order
  property_count: 7
  slug: Order
- name: OrderDelivery
  property_count: 0
  slug: OrderDelivery
- name: OrderDeliveryBase
  property_count: 4
  slug: OrderDeliveryBase
- name: OrderMaxarDelivery
  property_count: 1
  slug: OrderMaxarDelivery
- name: OrderPlanetDelivery
  property_count: 1
  slug: OrderPlanetDelivery
- name: OrderRequest
  property_count: 0
  slug: OrderRequest
- name: OrderStatus
  property_count: 0
  slug: OrderStatus
- name: PSSceneDataSpec
  property_count: 5
  slug: PSSceneDataSpec
- name: PlanetDeliveryProvider
  property_count: 1
  slug: PlanetDeliveryProvider
- name: PlanetNativeSearchQuery
  property_count: 0
  slug: PlanetNativeSearchQuery
- name: PlanetOrderRequest
  property_count: 1
  slug: PlanetOrderRequest
- name: PlanetOrderRequestBase
  property_count: 2
  slug: PlanetOrderRequestBase
- name: PlanetSearchQuery
  property_count: 1
  slug: PlanetSearchQuery
- name: PlanetSearchRequestBase
  property_count: 2
  slug: PlanetSearchRequestBase
- name: PlanetSearchResults
  property_count: 2
  slug: PlanetSearchResults
- name: PlanetSubscriptionDataFilterBase
  property_count: 1
  slug: PlanetSubscriptionDataFilterBase
- name: PlanetSubscriptionDataSpec
  property_count: 0
  slug: PlanetSubscriptionDataSpec
- name: PlanetSubscriptionRequest
  property_count: 1
  slug: PlanetSubscriptionRequest
- name: PlanetaryVariableDataSpec
  property_count: 3
  slug: PlanetaryVariableDataSpec
- name: Polygon
  property_count: 2
  slug: Polygon
- name: ProcessRequest
  property_count: 3
  slug: ProcessRequest
- name: ProcessRequestForBatch
  property_count: 3
  slug: ProcessRequestForBatch
- name: ProcessRequestForBatchV2
  property_count: 3
  slug: ProcessRequestForBatchV2
- name: Input
  property_count: 2
  slug: ProcessRequestInput
- name: Bounds
  property_count: 3
  slug: ProcessRequestInputBounds
- name: Bounds
  property_count: 3
  slug: ProcessRequestInputBoundsForBatchV2
- name: BoundsProperties
  property_count: 1
  slug: ProcessRequestInputBoundsProperties
- name: ProcessRequestInputData
  property_count: 0
  slug: ProcessRequestInputData
- name: Input
  property_count: 2
  slug: ProcessRequestInputForBatchV2
- name: ProcessRequestOutput
  property_count: 5
  slug: ProcessRequestOutput
- name: ProcessRequestOutputBatchResponse
  property_count: 2
  slug: ProcessRequestOutputBatchResponse
- name: ProcessRequestOutputBatchV2Response
  property_count: 2
  slug: ProcessRequestOutputBatchV2Response
- name: ProcessRequestOutputForBatch
  property_count: 1
  slug: ProcessRequestOutputForBatch
- name: ProcessRequestOutputForBatchV2
  property_count: 1
  slug: ProcessRequestOutputForBatchV2
- name: ProcessRequestOutputFormat
  property_count: 1
  slug: ProcessRequestOutputFormat
- name: image/jpeg
  property_count: 2
  slug: ProcessRequestOutputFormatJpeg
- name: application/json
  property_count: 1
  slug: ProcessRequestOutputFormatJson
- name: image/png
  property_count: 1
  slug: ProcessRequestOutputFormatPng
- name: image/tiff
  property_count: 1
  slug: ProcessRequestOutputFormatTiff
- name: zarr/array
  property_count: 1
  slug: ProcessRequestOutputFormatZarr
- name: ProcessRequestOutputResponse
  property_count: 2
  slug: ProcessRequestOutputResponse
- name: Quota
  property_count: 3
  slug: Quota
- name: QuotaExceededError
  property_count: 1
  slug: QuotaExceededError
- name: QuotaTpdiCollectionId
  property_count: 0
  slug: QuotaTpdiCollectionId
- name: ResourceReference
  property_count: 1
  slug: ResourceReference
- name: RestErrorWrapper
  property_count: 1
  slug: RestErrorWrapper
- name: sentinel-1-grd
  property_count: 3
  slug: S1Dataset
- name: S1Filtering
  property_count: 7
  slug: S1Filtering
- name: S1Processing
  property_count: 5
  slug: S1Processing
- name: S1ProcessingSpeckleFilterLEE
  property_count: 3
  slug: S1ProcessingSpeckleFilterLEE
- name: S1ProcessingSpeckleFilterNONE
  property_count: 1
  slug: S1ProcessingSpeckleFilterNONE
- name: sentinel-2-l1c
  property_count: 3
  slug: S2L1CDataset
- name: S2L1CFiltering
  property_count: 0
  slug: S2L1CFiltering
- name: sentinel-2-l2a
  property_count: 3
  slug: S2L2ADataset
- name: S2L2AFiltering
  property_count: 3
  slug: S2L2AFiltering
- name: S2Processing
  property_count: 1
  slug: S2Processing
- name: S3BucketInfo
  property_count: 5
  slug: S3BucketInfo
- name: S3BucketInfoTemplated
  property_count: 5
  slug: S3BucketInfoTemplated
- name: S3SlstrProcessing
  property_count: 1
  slug: S3SlstrProcessing
- name: S5PProcessing
  property_count: 1
  slug: S5PProcessing
- name: SearchQuery
  property_count: 0
  slug: SearchQuery
- name: SearchQueryBase
  property_count: 3
  slug: SearchQueryBase
- name: SearchResultBase
  property_count: 1
  slug: SearchResultBase
- name: SearchResults
  property_count: 0
  slug: SearchResults
- name: StatisticalDateTimeInterval
  property_count: 2
  slug: StatisticalDateTimeInterval
- name: StatisticalRequest
  property_count: 3
  slug: StatisticalRequest
- name: StatisticalRequestAggregation
  property_count: 1
  slug: StatisticalRequestAggregation
- name: StatisticalRequestAggregationWithoutEvalscript
  property_count: 6
  slug: StatisticalRequestAggregationWithoutEvalscript
- name: StatisticalRequestCalculations
  property_count: 0
  slug: StatisticalRequestCalculations
- name: StatisticalResponse
  property_count: 3
  slug: StatisticalResponse
- name: StatisticsDefinition
  property_count: 1
  slug: StatisticsDefinition
- name: Subscription
  property_count: 7
  slug: Subscription
- name: SubscriptionDelivery
  property_count: 0
  slug: SubscriptionDelivery
- name: SubscriptionDeliveryBase
  property_count: 3
  slug: SubscriptionDeliveryBase
- name: SubscriptionPlanetDelivery
  property_count: 1
  slug: SubscriptionPlanetDelivery
- name: SubscriptionRequest
  property_count: 0
  slug: SubscriptionRequest
- name: SubscriptionStatus
  property_count: 0
  slug: SubscriptionStatus
- name: TileStatus
  property_count: 0
  slug: TileStatus
- name: TilingGridDescriptor
  property_count: 3
  slug: TilingGridDescriptor
- name: TilingGridDescriptorProperties
  property_count: 4
  slug: TilingGridDescriptorProperties
- name: TilingGridSettings
  property_count: 4
  slug: TilingGridSettings
- name: TimeRange
  property_count: 2
  slug: TimeRange
- name: View
  property_count: 6
  slug: View
- name: ZArray
  property_count: 0
  slug: ZArray
- name: ZAttrs
  property_count: 0
  slug: ZAttrs
- name: ZarrArray
  property_count: 5
  slug: ZarrArray
- name: ZarrCollection
  property_count: 14
  slug: ZarrCollection
- name: ZarrCollectionAdditionalData
  property_count: 2
  slug: ZarrCollectionAdditionalData
- name: ZarrCollectionMetadata
  property_count: 5
  slug: ZarrCollectionMetadata
- name: ZarrCollectionUpdatePayload
  property_count: 1
  slug: ZarrCollectionUpdatePayload
- name: ZarrGetSingleArrayResponse
  property_count: 1
  slug: ZarrGetSingleArrayResponse
- name: ZarrQueryArraysResponse
  property_count: 1
  slug: ZarrQueryArraysResponse
- name: ZarrQueryCollectionsResponse
  property_count: 1
  slug: ZarrQueryCollectionsResponse
- name: ZarrSingleResponse
  property_count: 1
  slug: ZarrSingleResponse
jsonld:
- class_count: 0
  name: Sentinel Hub Api Context
  property_count: 0
  slug: sentinel-hub-api
- class_count: 278
  name: Sentinel Hub Context
  property_count: 0
  slug: sentinel-hub-context
layout: provider
modified: '2026-06-13'
name: Sentinel Hub
nav: Providers
network: true
overview: 'Sentinel Hub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Async Process API, Batch Statistical API, Batch V2 Process API, and 23 more. Tagged areas include Satellite Imagery, Geospatial, Remote Sensing, Earth Observation, and NDVI.


  The Sentinel Hub catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Sentinel Hub''s developer surface includes authentication, documentation, API reference, GitHub presence, and 12 more developer resources.'
plans:
- name: Sentinel Hub Plans Pricing
  plan_count: 2
  slug: sentinel-hub-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Sentinel Hub Rate Limits
  slug: sentinel-hub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sentinel Hub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sentinel-hub-jsonschema-spectral-rules
scopes:
- name: Sentinel Hub Scopes
  scope_count: 1
  slug: sentinel-hub-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 74.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sentinel-hub/sentinel-hub-2026-06-20T193707.png
security:
- kind: authentication
  name: Sentinel Hub Authentication
  slug: sentinel-hub-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sentinel Hub Domain Security
  slug: sentinel-hub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sentinel-hub
tags:
- Satellite Imagery
- Geospatial
- Remote Sensing
- Earth Observation
- NDVI
- Sentinel
- Landsat
- MODIS
- OGC
- STAC
- Satellite
website: https://www.sentinel-hub.com/
---
